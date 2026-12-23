import json
from datetime import date, timedelta

import pytest

from radar.config import load_cities, load_scoring
from radar.flights import Budget, FetchError, LegQuery, build_queries, fetch_leg, parse_items, slim, to_leg
from radar.windows import class_windows, generate_windows, weekend_windows
from tests.conftest import load_fixture


def test_to_leg_parses_fixture_non_stop():
    raw = load_fixture("ff_yyc_yvr_oneway.json")[0]
    leg = to_leg(raw, "YYC", "YVR", "America/Edmonton", "America/Vancouver")
    assert leg.stops == 0 and leg.price_cad_2pax > 0 and leg.layover_min == 0
    assert leg.dep.tzinfo is not None and leg.arr < leg.dep + timedelta(hours=3)
    assert leg.airlines and leg.flight_numbers[0].startswith(leg.airlines[0])


def test_to_leg_one_stop_layover():
    raw = load_fixture("ff_one_stop.json")[0]
    leg = to_leg(raw, "YYC", "LAS", "America/Edmonton", "America/Los_Angeles")
    assert leg.stops == 1 and 0 < leg.layover_min < 24 * 60
    assert leg.duration_min == pytest.approx((leg.arr - leg.dep).total_seconds() / 60)


def test_to_leg_drops_two_stop():
    raw = load_fixture("ff_two_stop.json")[0]
    assert to_leg(raw, "YYC", "MSY", "America/Edmonton", "America/Chicago") is None


def test_garbled_page_is_a_fetch_error():
    with pytest.raises(FetchError):
        parse_items("<html><body>unusual traffic</body></html>")


@pytest.mark.parametrize("body, words", [
    ("hash: '1', sideChannel: {}", "no data field"),
    ("data:[null,null], sideChannel: {}", "payload layout changed: 2 parts"),
    ("data:null, sideChannel: {}", "payload layout changed: NoneType"),
])
def test_changed_data_script_names_its_shape(body, words):
    page = f'<html><script class="ds:1">AF_initDataCallback({{key: "ds:1", {body}}});</script></html>'
    with pytest.raises(FetchError, match=words):
        parse_items(page)


def test_changed_payload_names_each_part():
    page = '<html><script class="ds:1">AF_initDataCallback({key: "ds:1", data:[[1,2,3],null], sideChannel: {}});</script></html>'
    with pytest.raises(FetchError, match=r"2 parts \[list 3, null\]"):
        parse_items(page)


def test_short_payload_names_what_is_inside_each_part():
    page = ('<html><script class="ds:1">AF_initDataCallback({key: "ds:1", '
            'data:[[[1],null,"abc",7],[[2,3,4]]], sideChannel: {}});</script></html>')
    with pytest.raises(FetchError, match=r"2 parts \[list 4, list 1\], expected 4 or more; "
                                         r"inside \[list 1, null, str 3, int \| list 3\]"):
        parse_items(page)
    long = ",".join(f"[{','.join(['1'] * 9)}]" for _ in range(3))
    page = f'<html><script class="ds:1">AF_initDataCallback({{key: "ds:1", data:[{long}], sideChannel: {{}}}});</script></html>'
    with pytest.raises(FetchError) as e:
        parse_items(page)
    assert len("FetchError: " + str(e.value)) <= 200   # fits the scan's 200-char error record whole


def test_page_without_ds1_names_title_and_scripts():
    page = ('<html><head><title>Google  Flights - Find Cheap Flights</title></head>'
            '<script class="ds:0">x</script><script class="ds:2">y</script><body>z</body></html>')
    with pytest.raises(FetchError, match=r"\d+ chars, ds scripts \[ds:0, ds:2\], title 'Google Flights - Find Cheap Flights'"):
        parse_items(page)
    with pytest.raises(FetchError, match=r"\d+ chars, ds scripts \[none\], title 'none'"):
        parse_items("<html><body>unusual traffic</body></html>")


def test_error_status_page_is_empty_and_counted():
    from radar import flights as fl
    page = ('<html><script class="ds:1">AF_initDataCallback({key: "ds:1", hash: "1", data:null, '
            'errorHasStatus: true, sideChannel: {}});</script></html>')
    before = fl.STATUS_ANSWERS["error_status"]
    assert parse_items(page) == []
    assert fl.STATUS_ANSWERS["error_status"] == before + 1


CLASSES = load_scoring().trip_classes
EVERY_DAY = {**CLASSES, "dayoff": {**CLASSES["dayoff"], "rotate_days": 1}}   # rotation off, to test roles


def test_build_queries_roles_and_filters():
    cities = [c for c in load_cities() if c.key in ("vancouver", "new_york")]
    ws = [w for w in generate_windows(date(2026, 11, 10), set()) if w.days_off[0] in (date(2026, 11, 20), date(2026, 11, 21))]
    qs = build_queries(cities, ws, date(2026, 11, 10), EVERY_DAY)
    sat = [q for q in qs if q.day == date(2026, 11, 21) and q.origin == "YVR"]      # Day N-1 for fri-off: unfiltered
    assert len(sat) == 1 and sat[0].earliest_arr_hour is None and sat[0].latest_arr_hour is None
    sun = [q for q in qs if q.day == date(2026, 11, 22) and q.origin == "YVR"]      # Day N (fri-off) and N-1 (mon-off)
    assert len(sun) == 1 and sun[0].latest_arr_hour is None
    mon = [q for q in qs if q.day == date(2026, 11, 23) and q.origin == "YVR"]      # Day N only
    assert mon[0].latest_arr_hour == 16 and mon[0].origin_tz == "America/Vancouver"
    thu = [q for q in qs if q.day == date(2026, 11, 19) and q.dest == "YVR"]
    assert thu[0].earliest_dep_hour == 19
    sat_out = [q for q in qs if q.day == date(2026, 11, 21) and q.dest == "YVR"]   # Day 1 (mon-off): whole day (D-50)
    assert len(sat_out) == 1 and sat_out[0].latest_dep_hour is None and sat_out[0].earliest_dep_hour is None
    assert all(q.max_stops == 1 for q in qs)


def test_budget_exhaustion_is_a_fetch_error(tmp_path):
    with pytest.raises(FetchError):
        fetch_leg(LegQuery("YYC", "YVR", date(2026, 12, 4)), Budget(max_attempts=0), cache_dir=tmp_path)


def _out_days(qs, dest):
    return {q.day for q in qs if q.origin == "YYC" and q.dest == dest}


def test_dayoff_rotation_covers_each_city_weekend_once_in_three_days():
    cities = [c for c in load_cities() if c.key == "new_york"]
    ws = generate_windows(date(2026, 11, 10), set(), 42, 112)
    days = [_out_days(build_queries(cities, ws, date(2026, 11, 10 + i), CLASSES), "EWR") for i in range(3)]
    every = {d for w in ws for d in w.out_dates}
    assert all(days) and set().union(*days) == every                                  # all weekends seen in 3 days
    assert sum(len(d) for d in days) == len(every)                                      # ...each exactly once
    jfk = [_out_days(build_queries(cities, ws, date(2026, 11, 10 + i), CLASSES), "JFK") for i in range(9)]
    assert set().union(*jfk) == every and sum(len(d) for d in jfk) == len(every)        # secondary: once in 9 days


def test_weekend_queries_are_non_stop_short_hops_with_basic_fares():
    ws = weekend_windows(date(2026, 11, 10), 3, 42, "17:30", "12:00")
    qs = build_queries(load_cities(), ws, date(2026, 11, 10), CLASSES)
    dests = {q.dest for q in qs if q.origin == "YYC"}
    assert dests == {"SFO", "YVR", "SEA", "LAS", "PDX", "DEN", "PSP"}                  # air time <= 180 min, first airport
    assert all(q.max_stops == 0 and q.key().endswith("-weekend") for q in qs)
    fri = [q for q in qs if q.dest == "YVR" and q.day == date(2026, 11, 13)]
    sat = [q for q in qs if q.dest == "YVR" and q.day == date(2026, 11, 14)]
    sun = [q for q in qs if q.origin == "YVR" and q.day == date(2026, 11, 15)]
    assert fri[0].earliest_dep_hour == 17 and sat[0].latest_dep_hour == 12 and sun[0].latest_arr_hour == 16


def test_classes_never_share_a_query():
    today = date(2026, 11, 10)   # both classes over the same weekends, to force same-day legs
    ws = generate_windows(today, set()) + weekend_windows(today, 3, 42, "17:30", "12:00")
    qs = build_queries([c for c in load_cities() if c.key == "vancouver"], ws, today, EVERY_DAY)
    both = {(q.origin, q.dest, q.day) for q in qs if q.trip_class == "weekend"} & {(q.origin, q.dest, q.day) for q in qs if q.trip_class == "dayoff"}
    assert both                                                                                         # same day, two queries
    assert len({q.key() for q in qs}) == len(qs)


def test_disabled_city_gets_no_queries():
    from dataclasses import replace
    cities = [replace(c, enabled=c.key != "vancouver") for c in load_cities() if c.key in ("vancouver", "seattle")]
    qs = build_queries(cities, generate_windows(date(2026, 11, 10), set()), date(2026, 11, 10), EVERY_DAY)
    assert qs and not any("YVR" in (q.origin, q.dest) for q in qs)


def test_daily_volume_stays_at_or_under_688():
    """Acceptance check 10 (v2): the dry-run query build over six weeks of scan days plans 572 to 688 a day (D-54)."""
    s, cities = load_scoring(), load_cities()
    ns = [len(build_queries(cities, class_windows(d, s, set()), d, s.trip_classes))
          for d in (date(2026, 11, 10) + timedelta(days=i) for i in range(42))]
    assert 500 <= min(ns) and max(ns) <= 688, (min(ns), max(ns))


def test_slim_items_parse_the_same():
    from radar.flights import slim
    for name, dest, tz in (("ff_yyc_yvr_oneway.json", "YVR", "America/Vancouver"), ("ff_one_stop.json", "LAS", "America/Los_Angeles")):
        for raw in load_fixture(name):
            assert to_leg(slim(raw), "YYC", dest, "America/Edmonton", tz) == to_leg(raw, "YYC", dest, "America/Edmonton", tz)


def test_corrupt_cache_file_is_a_miss(tmp_path):
    q = LegQuery("YYC", "YVR", date(2026, 12, 4))
    (tmp_path / f"{q.key()}.json").write_text("[[half-writ")
    with pytest.raises(FetchError, match="budget"):       # re-fetch attempted (no budget), no JSONDecodeError
        fetch_leg(q, Budget(max_attempts=0), cache_dir=tmp_path)


def test_error_status_is_counted_again_from_cache(tmp_path, monkeypatch):
    """A same-day re-run reads the leg from cache; Google's error status must still be counted (PR #14 review)."""
    import radar.flights as fl
    page = ('<html><script class="ds:1">AF_initDataCallback({key: "ds:1", hash: "1", data:null, '
            'errorHasStatus: true, sideChannel: {}});</script></html>')
    monkeypatch.setattr(fl, "_fetch_items", lambda q: fl.parse_items(page))
    q = LegQuery("YYC", "YVR", date(2026, 12, 4))
    fl.STATUS_ANSWERS["error_status"] = 0
    assert fetch_leg(q, Budget(max_attempts=2), sleep_range=(0, 0), cache_dir=tmp_path) == []
    assert fl.STATUS_ANSWERS["error_status"] == 1
    fl.STATUS_ANSWERS["error_status"] = 0                   # the re-run resets the count
    assert fetch_leg(q, Budget(max_attempts=0), cache_dir=tmp_path) == []   # cache hit, no network
    assert fl.STATUS_ANSWERS["error_status"] == 1


def test_every_query_allows_basic_fares_with_a_carry_on(monkeypatch):
    import radar.flights as fl
    seen = {}
    monkeypatch.setattr(fl, "create_query", lambda **kw: seen.update(kw))
    monkeypatch.setattr(fl, "fetch_flights_html", lambda q: "")
    monkeypatch.setattr(fl, "parse_items", lambda html: [])
    fl._fetch_items(LegQuery("YYC", "YVR", date(2026, 12, 11)))
    assert seen["exclude_basic_economy"] is False and seen["carry_on_bags"] == 1


def test_fresh_fetch_shows_basic_fares():
    """Live fetch 2026-11-09, YYC-YVR Fri 11 Dec, two adults, carry-on (acceptance check 3): with basic fares
    allowed Flair appears and WestJet's own flight is cheaper (WestJet Basic carries the bag)."""
    raw = load_fixture("ff_yyc_yvr_basic.json")
    legs = {k: [to_leg(it, "YYC", "YVR", "America/Edmonton", "America/Vancouver") for it in raw[k]]
            for k in ("exclude_basic_true", "exclude_basic_false")}
    assert not any("F8" in leg.airlines for leg in legs["exclude_basic_true"])
    assert any("F8" in leg.airlines for leg in legs["exclude_basic_false"])
    price = lambda k, num: min(leg.price_cad_2pax for leg in legs[k] if num in leg.flight_numbers)  # noqa: E731
    assert price("exclude_basic_false", "WS 101") < price("exclude_basic_true", "WS 101")        # 343 vs 450
    assert min(leg.price_cad_2pax for leg in legs["exclude_basic_false"]) == 241


def test_malformed_item_is_skipped_not_fatal(tmp_path):
    # Google item with a price and a segment but no departure date: skip that item, keep the rest.
    # Before the fix _dt raised TypeError outside fetch_leg's retry, which is not a FetchError, so the scan died
    # and every re-run that day crashed on the same cached item.
    good = slim(load_fixture("ff_yyc_yvr_oneway.json")[0])
    bad = json.loads(json.dumps(good))
    bad[0][2][0][20] = None
    q = LegQuery("YYC", "YVR", date(2026, 12, 11), origin_tz="America/Edmonton", dest_tz="America/Vancouver")
    (tmp_path / f"{q.key()}.json").write_text(json.dumps([bad, good]), encoding="utf-8")
    legs = fetch_leg(q, Budget(0), cache_dir=tmp_path)
    assert len(legs) == 1 and legs[0].price_cad_2pax > 0


def test_unknown_time_zone_is_not_swallowed_as_a_bad_item():
    # ZoneInfoNotFoundError is a KeyError: the malformed-item guard must not turn a misspelled city zone into
    # "no fares" for every query of that city (Codex review of the overnight branch).
    from zoneinfo import ZoneInfoNotFoundError
    raw = load_fixture("ff_yyc_yvr_oneway.json")[0]
    with pytest.raises(ZoneInfoNotFoundError):
        to_leg(raw, "YYC", "YVR", "America/Edmonton", "America/Vancuver")


def test_one_malformed_item_in_a_live_response_keeps_the_rest(tmp_path, monkeypatch):
    # slim runs on every item before caching; one item with no segment list raised there, the attempt was retried
    # and the whole query's fares were lost (Codex review of the overnight branch).
    good = load_fixture("ff_yyc_yvr_oneway.json")[0]
    monkeypatch.setattr("radar.flights._fetch_items", lambda q: [[[1, 2, None], [[None, 500]]], {"price": 1}, good])
    q = LegQuery("YYC", "YVR", date(2026, 12, 11), origin_tz="America/Edmonton", dest_tz="America/Vancouver")
    legs = fetch_leg(q, Budget(1), cache_dir=tmp_path, sleep_range=(0, 0), retry_wait=0)
    assert len(legs) == 1 and legs[0].price_cad_2pax > 0


@pytest.mark.parametrize("price", [True, 1e309, 10**400, -5, "499"])
def test_unreadable_price_drops_the_item(price):
    # Codex review: true read as a $1 fare, and 1e309 (json.loads gives inf) raised OverflowError outside the guard.
    raw = json.loads(json.dumps(load_fixture("ff_yyc_yvr_oneway.json")[0]))
    raw[1][0][1] = price
    assert to_leg(raw, "YYC", "YVR", "America/Edmonton", "America/Vancouver") is None


def test_error_status_page_pauses_longer_resets_and_caps(tmp_path, monkeypatch):
    """Backlog item 6: an error-status page earns a longer pause that grows in a row, a good page resets it, and the
    per-scan cap stops further pauses. Cache reads never pause and no page is fetched twice."""
    import radar.flights as fl
    err = ('<html><script class="ds:1">AF_initDataCallback({key: "ds:1", hash: "1", data:null, '
           'errorHasStatus: true, sideChannel: {}});</script></html>')
    pages = iter(["err", "err", "ok", "err", "err"])
    calls = []

    def fake_fetch(q):
        calls.append(q.key())
        return fl.parse_items(err) if next(pages) == "err" else []
    monkeypatch.setattr(fl, "_fetch_items", fake_fetch)
    sleeps = []
    monkeypatch.setattr(fl.time, "sleep", sleeps.append)
    fl.reset_error_pause()
    budget = Budget(max_attempts=10)

    def leg(n):
        return fetch_leg(LegQuery("YYC", "YVR", date(2026, 12, 1) + timedelta(days=n)), budget,
                         sleep_range=(0, 0), cache_dir=tmp_path, error_pause_step=20.0)

    leg(0); leg(1); leg(2)
    assert [s for s in sleeps if s] == [20.0, 40.0]           # grows while error pages come in a row; good page: none
    assert fl.ERROR_PAUSE["in_a_row"] == 0                     # the good page reset the row
    monkeypatch.setattr(fl, "ERROR_PAUSE_CAP_S", 70.0)        # 60 s used: only 10 s left under the cap
    leg(3); leg(4)
    assert [s for s in sleeps if s] == [20.0, 40.0, 10.0]     # capped, then no further pause
    assert fl.ERROR_PAUSE["total_s"] == 70.0
    n = len(sleeps)
    leg(0)                                                     # cache hit: no fetch, no pause
    assert len(sleeps) == n and len(calls) == 5 and budget.used == 5


def test_retry_waits_stop_at_the_per_scan_cap(tmp_path, monkeypatch):
    """Backlog item 7: each retry waits retry_wait until the scan's total reaches RETRY_WAIT_CAP_S; after that a
    retry gets no extra wait. Every attempt still takes one unit of budget and nothing is fetched more than twice."""
    import radar.flights as fl
    good = load_fixture("ff_yyc_yvr_oneway.json")[0]
    attempts = []

    def flaky(q):   # every query fails once, then answers
        attempts.append(q.key())
        if attempts.count(q.key()) == 1:
            raise FetchError("no data script in page (blocked, consent page or layout change)")
        return [good]
    monkeypatch.setattr(fl, "_fetch_items", flaky)
    sleeps = []
    monkeypatch.setattr(fl.time, "sleep", sleeps.append)
    monkeypatch.setattr(fl, "RETRY_WAIT_CAP_S", 70.0)
    fl.reset_error_pause()
    budget = Budget(max_attempts=10)
    for n in range(4):
        legs = fetch_leg(LegQuery("YYC", "YVR", date(2026, 12, 1) + timedelta(days=n), origin_tz="America/Edmonton",
                                  dest_tz="America/Vancouver"), budget, sleep_range=(0, 0), cache_dir=tmp_path,
                         retry_wait=30.0)
        assert len(legs) == 1
    assert [s for s in sleeps if s] == [30.0, 30.0, 10.0]     # capped at 70 s, then no further retry wait
    assert fl.RETRY_WAIT["total_s"] == 70.0 and budget.used == 8
    fl.reset_error_pause()
    assert fl.RETRY_WAIT["total_s"] == 0.0                    # a new scan starts with the full allowance


def test_waits_shrink_to_the_slack_before_the_deadline(monkeypatch):
    """Deadline guard: an optional wait is cut to the time the deadline can spare after EST_QUERY_S per query still
    to fetch, so waiting never pushes a query past the deadline. No deadline set: the wait is untouched."""
    import radar.flights as fl
    fl.reset_error_pause()
    assert fl._within_slack(30.0) == 30.0                       # no deadline (tests, other callers)
    monkeypatch.setattr(fl.time, "time", lambda: 1000.0)
    fl.SCAN_CLOCK.update(deadline_ts=1000.0 + 10 * fl.EST_QUERY_S + 12.0, remaining=10)
    assert fl._within_slack(30.0) == 12.0                       # 12 s to spare: cut from 30
    assert fl.SCAN_CLOCK["waits_cut_s"] == 18.0
    fl.SCAN_CLOCK["remaining"] = 20                             # more left to fetch than time allows: no wait at all
    assert fl._within_slack(30.0) == 0.0
    sleeps = []
    monkeypatch.setattr(fl.time, "sleep", sleeps.append)
    fl._retry_wait(30.0)
    fl.ERROR_PAUSE["in_a_row"] = 0
    fl._pause_after_page(True, 20.0)
    assert sleeps == [] and fl.RETRY_WAIT["total_s"] == 0.0 and fl.ERROR_PAUSE["total_s"] == 0.0
    fl.reset_error_pause()
    assert fl.SCAN_CLOCK["deadline_ts"] is None


LANDING = ('<html><head><title>Find Cheap Flights Worldwide &amp; Book Your Ticket - Google Flights</title></head>'
           '<script class="ds:1">AF_initDataCallback({key: "ds:1", data:[[null,null,0,"x"],[[8]]], sideChannel: {}});</script></html>')


def test_landing_page_is_a_refusal_and_is_not_retried(tmp_path, monkeypatch):
    import radar.flights as fl
    with pytest.raises(fl.RefusedError, match="Google refused the search"):
        parse_items(LANDING)
    monkeypatch.setattr(fl, "fetch_flights_html", lambda q: LANDING)
    monkeypatch.setattr(fl.time, "sleep", lambda s: None)
    budget = Budget(max_attempts=5)
    with pytest.raises(FetchError, match="Google refused the search"):
        fetch_leg(LegQuery("YYC", "YVR", date(2026, 12, 4)), budget, sleep_range=(0, 0), cache_dir=tmp_path)
    assert budget.used == 1 and not list(tmp_path.iterdir())   # one request, nothing cached


def test_bot_check_page_is_named():
    with pytest.raises(FetchError, match="asked for a bot check"):
        parse_items("<html><head><title>Verifying...</title></head><body></body></html>")
