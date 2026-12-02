# Iteration log

One line per `radar-daily` run (month one, 2026-11-10 to 2026-12-08): date, finding, action, PR.
The routine appends here; see `routine/PROMPT-daily.md`.

- 2026-11-10 | pass 3: none | finding: today's scan late (not run by 12:37 UTC); latest data 2026-11-09 pre-v2 | action: none | none
- 2026-11-11 | pass 3: none | finding: today's scan late (not run by 14:37 UTC); first v2 scan (2026-11-10) healthy, best score 52 | action: none | none
- 2026-11-12 | pass 3: none | finding: today's scan late (not run by 14:40 UTC); 2026-11-11 scan healthy, best score 50 | action: none | none
- 2026-11-13 | pass 3: none | tune: collecting 4/14 | finding: today's scan late (not run by 14:39 UTC); 2026-11-12 scan healthy, best score 56 (SF) | action: none | none
- 2026-11-14 | pass 3: none | tune: collecting 6/14 | finding: scan on time and healthy, best score 49 (Vancouver) | action: none | none
- 2026-11-15 | pass 3: none | tune: collecting 6/14 | finding: today's scan late (not run by 14:40 UTC); latest data 2026-11-14 healthy | action: none | none
- 2026-11-16 | pass 3: none | tune: collecting 7/14 | finding: today's scan late (not run by 14:40 UTC); week of Nov 8-15 healthy, 0 candidates, no fares at good or better on any route | action: none | none
- 2026-11-17 | pass 3: none | tune: collecting 9/14 | finding: scan on time and healthy (99.7%), best score 51 (Los Angeles) | action: none | none
- 2026-11-18 | pass 3: none | tune: collecting 10/14 | finding: scan on time and healthy (100%), best score 49 (Austin); no fares at good or better all week | action: none | none
- 2026-11-19 | pass 3: none | tune: collecting 10/14 | finding: today's scan late (requested 14:09 UTC after scan-starter fix D-83); latest data 2026-11-18 healthy | action: none | none
- 2026-11-20 | pass 3: none | tune: collecting 12/14 | finding: scan on time and healthy (99.8%), best score 51 (Austin); no fares at good or better all week | action: none | none
- 2026-11-21 | pass 3: none | tune: collecting 13/14 | finding: scan on time and healthy (100%), best score 56 (San Francisco); no fares at good or better all week | action: none | none
- 2026-11-22 | pass 3: none | tune: 16 tried, none kept | finding: scan on time and healthy (100%), best score 50 (San Francisco); no fares at good or better all week | action: none | none
- 2026-11-23 | pass 3: none | tune: 16 tried, none kept | finding: scan on time and healthy (99.8%), best score 61 (San Francisco, highest yet); first fares at exceptional vs rolling guides | action: none | none
- 2026-11-24 | pass 3: none | tune: 16 tried, none kept | finding: today's scan not yet run at routine time (latest 2026-11-23, healthy) | action: opened #6 | https://github.com/WilliamEbong/spontaneous-travel-radar/pull/6
- 2026-11-24 (second run) | pass 3: none | tune: already ran (16 tried, none kept) | finding: late scan healthy (100%); broad fare drop, best score 68 (Las Vegas, Toronto); LA ladder 21% exceptional | action: merged #6 | https://github.com/WilliamEbong/spontaneous-travel-radar/pull/6
- 2026-11-25 | pass 3: none | tune: 16 tried, kept: share_1 0.75→0.85, rolling good 25→35 | finding: scan healthy (100%), best score 65 (Toronto); 5 routes ~20%+ at exceptional (flag) | action: opened #9 | https://github.com/WilliamEbong/spontaneous-travel-radar/pull/9
- 2026-11-26 | pass 3: 1 candidate (New York 23-25 Jan, 75), no hits | tune: 14 tried, none kept | finding: first candidates (NY, Vancouver at 70); NY pass 2 found no lodging within 6 km (first time); 7 routes >20% at exceptional (flag) | action: merged #9, opened #10 | https://github.com/WilliamEbong/spontaneous-travel-radar/pull/10
- 2026-11-27 | pass 3: 1 candidate (Toronto 29-30 Jan, 79), no hits | tune: 16 tried, kept: share_0 0.60→0.65, rolling typical 50→55 | finding: scan healthy (100%); Toronto near miss one point under 80; 12 routes >20% at exceptional (flag) | action: merged #10, opened #11 | https://github.com/WilliamEbong/spontaneous-travel-radar/pull/11
- 2026-11-28 | pass 3: none (Toronto 20-22 Mar dropped at pass 2, 68) | tune: 13 tried, kept: share_0 0.65→0.70 | finding: scan healthy (100%); 9 routes >20% at exceptional (flag); backlog empty | action: merged #11 | https://github.com/WilliamEbong/spontaneous-travel-radar/pull/11
- 2026-11-29 | pass 3: none | tune: 13 tried, none kept | finding: trips found falling (city-weekends with trips 88, 57, 29; non-stops 34 to 10; LA, SF, Quebec City none) at 99.8% coverage; 13 routes >20% at exceptional (flag) | action: opened #12 | https://github.com/WilliamEbong/spontaneous-travel-radar/pull/12
- 2026-11-30 | pass 3: 3 candidates, 3 hits (Seattle 29-30 Jan 90, Seattle 30-31 Jan 90, Toronto 30-31 Jan 88; learning run) | tune: 13 tried, none kept | finding: trips found still falling (23 city-windows) at 99.8% coverage, cause unknown; 13 routes >20% at exceptional (flag); PR #12 merge blocked by session permission, left open | action: opened #13 | https://github.com/WilliamEbong/spontaneous-travel-radar/pull/13
- 2026-12-01 | pass 3: 3 candidates, 3 hits (Seattle 26-27 Feb 94, New York 5-6 Feb 86, San Francisco 22-24 Jan 82; learning run) | tune: 13 tried, none kept | finding: trips found recovered (118 city-windows, 179 trips) at 99.8% coverage; 30 trips at 70+ (high); 11 routes >20% at exceptional (flag); PRs #12, #13 reviewed clean but merge blocked by session permission | action: none | none
- 2026-12-02 | pass 3: 3 candidates, 1 hit (San Francisco 29-30 Jan 84; learning run; Nashville and Denver near misses 76) | tune: 13 tried, none kept | finding: scan healthy (99.8%); first-pass 70+ back to 4 from 30 | action: merged #12, merged #13 | https://github.com/WilliamEbong/spontaneous-travel-radar/pull/13
