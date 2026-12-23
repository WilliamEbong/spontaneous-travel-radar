"""One-off: print the shape of what Google Flights sends now (5 requests)."""
import json
import re
import time

from fast_flights import FlightQuery, Passengers, create_query
from fast_flights.fetcher import fetch_flights_html
from selectolax.lexbor import LexborHTMLParser


def q(bags=1, stops=0, lang="", **f):
    return create_query(flights=[FlightQuery("2027-02-05", "YYC", "YVR", **f)], trip="one-way", language=lang,
                        passengers=Passengers(adults=2), currency="CAD", max_stops=stops, carry_on_bags=bags,
                        exclude_basic_economy=False)


def outline(x, depth=0):
    if isinstance(x, list):
        if depth >= 7:
            return f"<list {len(x)}>"
        return "[" + ", ".join(outline(c, depth + 1) for c in x[:12]) + (f", ...{len(x)}" if len(x) > 12 else "") + "]"
    if isinstance(x, str):
        return repr(x[:60])
    return repr(x)


for label, query in (("scan-like", q(earliest_departure_hour=17)), ("no hours", q()), ("no bag", q(bags=0)),
                     ("bare, any stops", q(bags=0, stops=None)), ("english", q(lang="en"))):
    time.sleep(6)
    print(f"\n===== {label}: {query.url() if hasattr(query, 'url') else ''}")
    try:
        html = fetch_flights_html(query)
    except Exception as e:  # noqa: BLE001
        print(type(e).__name__, e)
        continue
    tree = LexborHTMLParser(html)
    t = tree.css_first("title")
    print(len(html), "chars; title:", t.text() if t else None)
    print("AC/WS flight-like strings:", len(re.findall(r'\["(?:AC|WS|F8|PD)","\d+"', html)), "aria price labels:",
          len(re.findall(r"Canadian dollars", html)))
    for n in tree.css("script"):
        c, s = n.attributes.get("class") or "", n.text()
        if "ds:" not in c and "AF_initDataCallback" not in s:
            continue
        print(f"-- {c}: {len(s)} chars; head {s[:70]!r} tail {s[-70:]!r}")
        if "data:" in s:
            d = s.split("data:", 1)[1].rsplit(",", 1)[0]
            try:
                print(outline(json.loads(d))[:5000])
            except ValueError as e:
                print("not json:", e, d[:300])
