"""One-off: old address vs the search address, same client and queries."""
import time
from datetime import date

import fast_flights.fetcher as f
from selectolax.lexbor import LexborHTMLParser

from radar import flights as rf

CASES = [("YVR", date(2027, 2, 5), 17), ("SEA", date(2027, 2, 12), None), ("DEN", date(2027, 3, 12), 19)]
TZ = {"YVR": "America/Vancouver", "SEA": "America/Los_Angeles", "DEN": "America/Denver"}
real = f.fetch_flights_html


def probe(url, dest, day, hour):
    seen = {}

    def spy(q):
        f.URL = url
        seen["html"] = real(q)
        return seen["html"]
    rf.fetch_flights_html = spy
    q = rf.LegQuery("YYC", dest, day, earliest_dep_hour=hour, dest_tz=TZ[dest])
    before = rf.STATUS_ANSWERS["error_status"]
    try:
        items = rf._fetch_items(q)
        legs = [x for it in items if (s := rf.slim(it)) and (x := rf.to_leg(s, "YYC", dest, q.origin_tz, q.dest_tz))]
        out = f"{len(items)} items, {len(legs)} legs, error_status={rf.STATUS_ANSWERS['error_status'] - before}"
        for x in sorted(legs, key=lambda x: x.price_cad_2pax)[:2]:
            out += f"\n      ${x.price_cad_2pax} {x.flight_numbers} {x.dep:%m-%d %H:%M} -> {x.arr:%H:%M} stops={x.stops}"
    except Exception as e:  # noqa: BLE001
        out = f"{type(e).__name__}: {str(e)[:260]}"
    t = LexborHTMLParser(seen.get("html", "")).css_first("title")
    print(f"{url.rsplit('/', 1)[1]:8} {dest} title={t.text() if t else None!r}: {out}", flush=True)


OLD, NEW = "https://www.google.com/travel/flights", "https://www.google.com/travel/flights/search"
for dest, day, hour in CASES:
    for url in (NEW, OLD) if dest == "YVR" else (NEW,):
        probe(url, dest, day, hour)
        time.sleep(6)
