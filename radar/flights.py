"""Google Flights one-way legs via fast-flights' fetcher, with our own payload parser.

fast-flights 3.1.0's parser reads only payload[3][0] ("other flights") and drops payload[2][0]
("best flights"), which often holds the cheapest fare (docs/notes/day-one-smoke.md), so
parse_items reads both lists from the raw page.
"""
import json
import math
import random
import sys
import time
import zlib
from dataclasses import dataclass
from datetime import date, datetime
from pathlib import Path
from zoneinfo import ZoneInfo

from fast_flights import FlightQuery, Passengers, create_query
from fast_flights.fetcher import fetch_flights_html
from selectolax.lexbor import LexborHTMLParser

from radar.config import City, write_atomic
from radar.windows import Window

HOME = "YYC"
HOME_TZ = "America/Edmonton"



@dataclass(frozen=True)
class LegQuery:
    origin: str
    dest: str
    day: date
    earliest_dep_hour: int | None = None
    latest_dep_hour: int | None = None
    earliest_arr_hour: int | None = None
    latest_arr_hour: int | None = None
    max_stops: int = 1
    origin_tz: str = HOME_TZ
    dest_tz: str = HOME_TZ
    trip_class: str = "dayoff"

    def key(self) -> str:
        return (f"{self.origin}-{self.dest}-{self.day}-{self.earliest_dep_hour}-{self.latest_dep_hour}"
                f"-{self.earliest_arr_hour}-{self.latest_arr_hour}-s{self.max_stops}"
                + ("" if self.trip_class == "dayoff" else f"-{self.trip_class}"))


@dataclass(frozen=True)
class Leg:
    origin: str
    dest: str
    dep: datetime                    # tz-aware, local to the origin airport
    arr: datetime                    # tz-aware, local to the destination airport
    airlines: tuple[str, ...]        # IATA carrier codes, in segment order
    flight_numbers: tuple[str, ...]
    stops: int
    layover_min: int                 # 0 when non-stop
    duration_min: int
    price_cad_2pax: int              # carry-on included, 2 adults


class FetchError(Exception):
    """Blocked page, parse failure or exhausted budget. No flights is an empty list, not this."""


class RefusedError(FetchError):
    """Google sent its generic landing page instead of the search (most queries since 17 Dec). A retry got the
    same page on 23 Dec, so fetch_leg does not retry it; BLOCK_STREAK in main.py then ends the scan."""


class Budget:
    """Fetch attempts shared by one scan, retries included."""

    def __init__(self, max_attempts: int = 900):
        self.max_attempts = max_attempts
        self.used = 0

    def take(self) -> bool:
        if self.used >= self.max_attempts:
            return False
        self.used += 1
        return True


STATUS_ANSWERS = {"error_status": 0}   # pages Google answered with errorHasStatus (counted as "no flights"); reset per scan

# Backlog item 6: after a fresh error-status page, wait longer before the next query (step x pages in a row, at most
# ERROR_PAUSE_MAX_S each), within ERROR_PAUSE_CAP_S extra per scan so the scan stays inside the job timeout.
# No extra requests: the page is not fetched again. Reset per scan, like STATUS_ANSWERS.
ERROR_PAUSE_MAX_S = 60.0
ERROR_PAUSE_CAP_S = 30 * 60.0
ERROR_PAUSE = {"in_a_row": 0, "total_s": 0.0}

# Backlog item 7: the wait before a retry counts against RETRY_WAIT_CAP_S per scan; past it a retry goes after the
# normal short pause only. On 11 and 12 Dec about 116 retries x 30 s ran the scan into its 110-minute deadline.
# No extra requests: the retry was already allowed and still takes one unit of budget. Reset per scan.
RETRY_WAIT_CAP_S = 15 * 60.0
RETRY_WAIT = {"total_s": 0.0}

# Deadline guard: the two optional waits above (retry wait, error-page pause) only spend time the scan can spare.
# The scan loop sets SCAN_CLOCK["deadline_ts"] and, before each query, how many uncached queries are left (this one
# included). A wait is cut to the slack: time to the deadline minus EST_QUERY_S per query still to fetch (5.3 s
# an attempt on 11-12 Dec, plus about 30% retries, with a margin). So waiting can never push a query past the
# deadline; only the fetching itself can. No deadline set (tests, other callers): the caps above are the only limit.
EST_QUERY_S = 8.0
SCAN_CLOCK = {"deadline_ts": None, "remaining": 0, "waits_cut_s": 0.0}


def reset_error_pause() -> None:
    """Per-scan reset of the error-page pauses, the retry-wait total and the deadline guard."""
    ERROR_PAUSE.update(in_a_row=0, total_s=0.0)
    RETRY_WAIT.update(total_s=0.0)
    SCAN_CLOCK.update(deadline_ts=None, remaining=0, waits_cut_s=0.0)


def _within_slack(wait: float) -> float:
    """The part of an optional wait the deadline can spare (all of it when no deadline is set)."""
    if wait <= 0 or SCAN_CLOCK["deadline_ts"] is None:
        return wait
    slack = SCAN_CLOCK["deadline_ts"] - time.time() - SCAN_CLOCK["remaining"] * EST_QUERY_S
    allowed = max(0.0, min(wait, slack))
    SCAN_CLOCK["waits_cut_s"] += wait - allowed
    return allowed


def _retry_wait(retry_wait: float) -> None:
    wait = _within_slack(min(retry_wait, RETRY_WAIT_CAP_S - RETRY_WAIT["total_s"]))
    if wait > 0:
        RETRY_WAIT["total_s"] += wait
        time.sleep(wait)


def _pause_after_page(was_error: bool, step_s: float) -> None:
    """Longer wait after an error-status page, growing while they come in a row; a good page resets the row."""
    if not was_error:
        ERROR_PAUSE["in_a_row"] = 0
        return
    ERROR_PAUSE["in_a_row"] += 1
    wait = _within_slack(min(step_s * ERROR_PAUSE["in_a_row"], ERROR_PAUSE_MAX_S, ERROR_PAUSE_CAP_S - ERROR_PAUSE["total_s"]))
    if wait > 0:
        ERROR_PAUSE["total_s"] += wait
        time.sleep(wait)


def _page_shape(tree, html: str) -> str:
    """What a page without the ds:1 script looked like: size, the ds:* scripts it does carry and its title, so the
    health panel can tell a block or consent page from Google moving the data (17-20 Dec scans)."""
    title = tree.css_first("title")
    title = " ".join(title.text().split())[:40] if title is not None else "none"
    ds = sorted({c for n in tree.css("script") for c in (n.attributes.get("class") or "").split() if c.startswith("ds:")})
    return f"{len(html)} chars, ds scripts [{', '.join(ds[:8]) or 'none'}], title '{title}'"   # title last: errors are cut at 200 chars


def _parts_shape(payload: list) -> str:
    """Each top part as type/length, e.g. [list 3, null]: enough to see where the itineraries went."""
    def one(p):
        return "null" if p is None else f"list {len(p)}" if isinstance(p, list) else type(p).__name__
    return "[" + ", ".join(one(p) for p in payload[:6]) + "]"


def _inside_shape(payload: list) -> str:
    """One level further in, for a payload too short to parse: the 21-22 Dec scans got [list 4, list 1] on most
    queries and the top shape alone cannot say whether that is a no-results page or the itineraries moved."""
    def one(p):
        if p is None:
            return "null"
        if isinstance(p, list):
            return f"list {len(p)}"
        if isinstance(p, str):
            return f"str {len(p)}"
        return type(p).__name__
    return " | ".join(", ".join(one(c) for c in part[:5]) if isinstance(part, list) else one(part)
                      for part in payload[:3])


def _title(tree) -> str:
    node = tree.css_first("title")
    return " ".join(node.text().split()) if node is not None else ""


def parse_items(html: str) -> list:
    """Raw itinerary items from a Google Flights page: best list + other list. A page flagged errorHasStatus reads
    as no flights (unchanged) but is counted, so scan health can tell Google's error status from a real empty day."""
    tree = LexborHTMLParser(html)
    script = tree.css_first(r"script.ds\:1")
    if script is None:
        if _title(tree).startswith("Verifying"):   # clears on a retry on a good day, so it keeps its one retry
            raise FetchError(f"Google asked for a bot check instead of answering ({len(html)} chars, title 'Verifying...')")
        raise FetchError(f"no data script in page (blocked, consent page or layout change): {_page_shape(tree, html)}")
    text = script.text()
    if "data:" not in text:   # a bare IndexError here told the 17-18 Dec scans nothing; name the shape instead
        raise FetchError(f"data script has no data field ({len(text)} chars)")
    data = text.split("data:", 1)[1].rsplit(",", 1)[0]
    if data.endswith("errorHasStatus: true"):
        STATUS_ANSWERS["error_status"] += 1
        return []
    payload = json.loads(data)
    if not isinstance(payload, list) or len(payload) < 4:
        if not isinstance(payload, list):
            raise FetchError(f"payload layout changed: {type(payload).__name__}, expected 4 or more")
        if _title(tree).startswith("Find Cheap Flights"):   # the title every such page carried on 23 Dec
            raise RefusedError("Google refused the search: it sent its generic landing page, with no flights")
        # inside last: errors are cut at 200 chars, so the deeper detail is what gets trimmed
        raise FetchError(f"payload layout changed: {len(payload)} parts {_parts_shape(payload)}, expected 4 or more; "
                         f"inside [{_inside_shape(payload)}]")
    return [it for part in (payload[2], payload[3]) if part and part[0] for it in part[0]]


def _hm(v) -> tuple[int, int]:
    # Google omits zero parts: [8] = 08:00, [None, 31] = 00:31, None = 00:00
    p = [*(v or []), None, None]
    return p[0] or 0, p[1] or 0


def _dt(d, t, tz: str) -> datetime:
    return datetime(*d, *_hm(t), tzinfo=ZoneInfo(tz))


def to_leg(raw, origin: str, dest: str, origin_tz: str, dest_tz: str) -> Leg | None:
    """One raw Google item -> Leg; None for 2+ stops, a missing price or a malformed item."""
    ZoneInfo(origin_tz), ZoneInfo(dest_tz)   # a bad zone is our config, not Google's payload: raise, outside the guard
    try:
        return _to_leg(raw, origin, dest, origin_tz, dest_tz)
    except (IndexError, KeyError, OverflowError, TypeError, ValueError):   # Google's payload is untrusted: one bad item must not end the scan
        return None


def _to_leg(raw, origin: str, dest: str, origin_tz: str, dest_tz: str) -> Leg | None:
    price = raw[1][0][1]
    segs = raw[0][2]
    if type(price) not in (int, float) or not math.isfinite(price) or price <= 0:   # not true, inf, NaN or text
        return None
    if not segs or len(segs) > 2:
        return None
    dep = _dt(segs[0][20], segs[0][8], origin_tz)
    arr = _dt(segs[-1][21], segs[-1][10], dest_tz)
    layover = 0
    for a, b in zip(segs, segs[1:]):  # both times local to the connecting airport
        layover += int((datetime(*b[20], *_hm(b[8])) - datetime(*a[21], *_hm(a[10]))).total_seconds() // 60)
    carriers = [s[22][0] for s in segs if s[22]]
    return Leg(
        origin=origin, dest=dest, dep=dep, arr=arr,
        airlines=tuple(dict.fromkeys(carriers)),
        flight_numbers=tuple(f"{s[22][0]} {s[22][1]}" for s in segs if s[22] and s[22][1]),
        stops=len(segs) - 1, layover_min=layover,
        duration_min=int((arr - dep).total_seconds() // 60), price_cad_2pax=int(price),
    )


def _weekend(w: Window) -> date:
    return next(d for d in w.days_off if d.weekday() == 5)


SECONDARY_FACTOR = 3   # ponytail: secondary airports (JFK, MDW, OAK, ...) come round a third as often (every 9 days); lower it if they find deals


def _due(city_airport: str, weekend: date, scan_date: date, every: int) -> bool:
    """Day-off rotation (D-52): a city-airport-weekend, all its legs together, every `every` days. The crc32
    offset is per city-airport and consecutive weekends step through the residues, so each day carries an
    even share of the weekends. crc32, not hash(): str hashes are salted per process."""
    return (zlib.crc32(city_airport.encode()) + weekend.toordinal() // 7 - scan_date.toordinal()) % every == 0


def _merge(roles: list[dict]) -> dict:
    """Loosest filter across roles: a bound survives only if every role sets it."""
    out = {}
    for f, pick in (("earliest_dep_hour", min), ("latest_dep_hour", max),
                    ("earliest_arr_hour", min), ("latest_arr_hour", max)):
        vals = [r.get(f) for r in roles]
        out[f] = None if None in vals else pick(vals)
    return out


def build_queries(cities: list[City], windows: list[Window], scan_date: date, classes: dict) -> list[LegQuery]:
    """classes: config/scoring.yaml trip_classes. Day-off: every airport, max one stop, city-weekends rotated.
    Weekend: daily, first airport only, non-stop, cities within max_air_min. The classes never share a query."""
    weekends = sorted({_weekend(w) for w in windows})
    roles: dict[tuple, list[dict]] = {}
    order: dict[tuple, tuple] = {}
    for w in windows:
        cfg, wkd = classes[w.trip_class], _weekend(w)
        wk = weekends.index(wkd)
        late = None if w.depart_to.hour == 23 else w.depart_to.hour   # 23:59 = any time on Day 1 (D-50)
        for c in cities:
            if not c.enabled:
                continue   # switched off on the dashboard: no requests spent on it
            if w.trip_class == "weekend":
                if c.air_time_min > cfg["max_air_min"]:
                    continue
                airports = c.airports[:1]   # the preferred non-stop airport
            else:
                every = cfg["rotate_days"]
                airports = [a for i, a in enumerate(c.airports)
                            if _due(f"{c.key}:{a}", wkd, scan_date, every * (SECONDARY_FACTOR if i else 1))]
            for i, apt in enumerate(airports):
                for o, d, day, role in (
                    (HOME, apt, w.out_dates[0], {"earliest_dep_hour": w.depart_from.hour}),
                    (HOME, apt, w.out_dates[1], {"latest_dep_hour": late}),
                    (apt, HOME, w.back_dates[0], {}),                     # may land after midnight: exact check in itineraries
                    (apt, HOME, w.back_dates[1], {"latest_arr_hour": w.return_to.hour}),
                ):
                    k = (o, d, day, c.tz, w.trip_class)
                    roles.setdefault(k, []).append(role)
                    order[k] = min(order.get(k, (99,)), (wk, i, day.toordinal()))
    qs = []
    for (o, d, day, tz, cls), rs in sorted(roles.items(), key=lambda kv: order[kv[0]]):
        qs.append(LegQuery(o, d, day, **_merge(rs), max_stops=0 if cls == "weekend" else 1,
                           origin_tz=HOME_TZ if o == HOME else tz, dest_tz=HOME_TZ if d == HOME else tz, trip_class=cls))
    return qs


def _fetch_items(q: LegQuery) -> list:
    query = create_query(
        flights=[FlightQuery(q.day.isoformat(), q.origin, q.dest,
                             earliest_departure_hour=q.earliest_dep_hour, latest_departure_hour=q.latest_dep_hour,
                             earliest_arrival_hour=q.earliest_arr_hour, latest_arrival_hour=q.latest_arr_hour)],
        trip="one-way", passengers=Passengers(adults=2), currency="CAD", max_stops=q.max_stops,
        carry_on_bags=1, exclude_basic_economy=False,   # basic fares in both classes (v2): AC/WestJet Basic carry a bag, Google prices Flair's
    )
    return parse_items(fetch_flights_html(query))


SEG_KEEP = (3, 6, 8, 10, 11, 20, 21, 22)   # the segment fields to_leg reads


def slim(it) -> list | None:
    """Same positional shape as a raw item, unused fields dropped (~1.2 KB -> ~0.2 KB per itinerary); None for an
    item without a readable segment list, so one malformed item never costs the query's other fares."""
    try:
        price = it[1][0][1]
    except (IndexError, KeyError, TypeError):
        price = None
    try:
        segs = [[s[i] if i in SEG_KEEP and i < len(s) else None for i in range(23)] for s in it[0][2]]
        return [[it[0][0], it[0][1], segs], [[None, price]]]
    except (IndexError, KeyError, TypeError):
        return None


def fetch_leg(q: LegQuery, budget: Budget, *, sleep_range=(3.0, 7.0), cache_dir=None, retry_wait=30.0,
              error_pause_step=0.0) -> list[Leg]:
    """Cached per scan day; every network attempt (retries too) takes one unit of budget. With error_pause_step > 0
    (live scans), a fresh error-status page is followed by a longer pause (_pause_after_page); cache reads never pause."""
    path = Path(cache_dir or f"data/cache/{date.today()}") / f"{q.key()}.json"
    try:
        items = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, ValueError):   # missing or half-written cache file = cache miss
        items = None
    marker = path.with_suffix(".error_status")   # this leg's page was Google's error status: count it on cache reads too
    if items is not None and marker.exists():
        STATUS_ANSWERS["error_status"] += 1
    if items is None:
        seen = STATUS_ANSWERS["error_status"]
        items, err = None, None
        for attempt in range(2):
            if not budget.take():
                raise FetchError("budget")
            if attempt:
                _retry_wait(retry_wait)
            time.sleep(random.uniform(*sleep_range))
            try:
                items = [x for it in _fetch_items(q) if (x := slim(it)) is not None]
                break
            except RefusedError:
                raise
            except Exception as e:  # noqa: BLE001 - any fetch/parse failure gets one retry
                err = e
                print(f"fetch {q.key()} attempt {attempt + 1}: {type(e).__name__}: {e}", file=sys.stderr)
        if items is None:
            raise FetchError(f"{type(err).__name__}: {err}")
        was_error = STATUS_ANSWERS["error_status"] > seen
        if was_error:
            write_atomic(marker, "1")
        write_atomic(path, json.dumps(items))
        if error_pause_step > 0:
            _pause_after_page(was_error, error_pause_step)
    return [leg for it in items if (leg := to_leg(it, q.origin, q.dest, q.origin_tz, q.dest_tz))]
