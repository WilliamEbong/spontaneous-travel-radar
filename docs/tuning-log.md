# Tuning log

Every trial of the nightly self-tuning loop (`scripts/tune_loop.py`, `docs/TUNING-PLAN.md`, D-82), newest last.
Score: the hindsight price score on the train days, 0 to 100, higher is better; a trial is kept only when it wins by
1 point or more without crossing a guardrail. Holdout: the same score on the last 7 scan days, never used to pick a
trial (it can only veto a whole night). Parts: deal and ladder F0.5 (candidates, good-or-better calls), the share of
judged trips called good or better and sent for a closer look. Undo a kept change: revert its `tune:` commit.

| date | # | change | score | holdout | parts after | result |
|---|---|---|---|---|---|---|
| 2026-11-22 | 1 | price_curve.share_0 0.60 → 0.55 | 0.00 → 0.00 | 0.00 → 0.00 | deal 0.00, ladder 0.00, good 0%, closer look 0.0%, n 369 | reverted: not better by 1 |
| 2026-11-22 | 2 | rolling_ladder.good 25 → 20 | 0.00 → 0.00 | 0.00 → 0.00 | deal 0.00, ladder 0.00, good 0%, closer look 0.0%, n 369 | reverted: not better by 1 |
| 2026-11-22 | 3 | weekend.candidate_threshold 70 → 68 | 0.00 → 0.00 | 0.00 → 0.00 | deal 0.00, ladder 0.00, good 0%, closer look 0.0%, n 369 | reverted: not better by 1 |
| 2026-11-22 | 4 | rolling_window_days 60 → 45 | 0.00 → 0.00 | 0.00 → 0.00 | deal 0.00, ladder 0.00, good 0%, closer look 0.0%, n 369 | reverted: not better by 1 |
| 2026-11-22 | 5 | dayoff.candidate_threshold 70 → 68 | 0.00 → 0.00 | 0.00 → 0.00 | deal 0.00, ladder 0.00, good 0%, closer look 0.0%, n 369 | reverted: not better by 1 |
| 2026-11-22 | 6 | price_curve.share_2 1.00 → 0.95 | 0.00 → 0.00 | 0.00 → 0.00 | deal 0.00, ladder 0.00, good 0%, closer look 0.0%, n 369 | reverted: not better by 1 |
| 2026-11-22 | 7 | price_curve.share_1 0.75 → 0.70 | 0.00 → 0.00 | 0.00 → 0.00 | deal 0.00, ladder 0.00, good 0%, closer look 0.0%, n 369 | reverted: not better by 1 |
| 2026-11-22 | 8 | rolling_ladder.typical 50 → 45 | 0.00 → 0.00 | 0.00 → 0.00 | deal 0.00, ladder 0.00, good 0%, closer look 0.0%, n 369 | reverted: not better by 1 |
| 2026-11-22 | 9 | dayoff.candidate_threshold 70 → 72 | 0.00 → 0.00 | 0.00 → 0.00 | deal 0.00, ladder 0.00, good 0%, closer look 0.0%, n 369 | reverted: not better by 1 |
| 2026-11-22 | 10 | rolling_ladder.good 25 → 30 | 0.00 → 0.00 | 0.00 → 0.00 | deal 0.00, ladder 0.00, good 0%, closer look 0.0%, n 369 | reverted: not better by 1 |
| 2026-11-22 | 11 | price_curve.share_2 1.00 → 1.05 | 0.00 → 0.00 | 0.00 → 0.00 | deal 0.00, ladder 0.00, good 0%, closer look 0.0%, n 369 | reverted: not better by 1 |
| 2026-11-22 | 12 | price_curve.share_0 0.60 → 0.65 | 0.00 → 0.00 | 0.00 → 0.00 | deal 0.00, ladder 0.00, good 0%, closer look 0.0%, n 369 | reverted: not better by 1 |
| 2026-11-22 | 13 | price_curve.share_1 0.75 → 0.80 | 0.00 → 0.00 | 0.00 → 0.00 | deal 0.00, ladder 0.00, good 0%, closer look 0.0%, n 369 | reverted: not better by 1 |
| 2026-11-22 | 14 | rolling_window_days 60 → 75 | 0.00 → 0.00 | 0.00 → 0.00 | deal 0.00, ladder 0.00, good 0%, closer look 0.0%, n 369 | reverted: not better by 1 |
| 2026-11-22 | 15 | rolling_ladder.typical 50 → 55 | 0.00 → 0.00 | 0.00 → 0.00 | deal 0.00, ladder 0.00, good 0%, closer look 0.0%, n 369 | reverted: not better by 1 |
| 2026-11-22 | 16 | weekend.candidate_threshold 70 → 72 | 0.00 → 0.00 | 0.00 → 0.00 | deal 0.00, ladder 0.00, good 0%, closer look 0.0%, n 369 | reverted: not better by 1 |
| 2026-11-22 | night | 16 trials, 0 kept: no change | 0.00 → 0.00 | 0.00 → 0.00 | hindsight, 14 scan days 2026-11-09 to 2026-11-22 | |
| 2026-11-23 | 1 | price_curve.share_0 0.60 → 0.65 | 0.00 → 0.00 | 9.16 → 9.16 | deal 0.00, ladder 0.00, good 0%, closer look 0.0%, n 591 | reverted: not better by 1 |
| 2026-11-23 | 2 | rolling_ladder.good 25 → 30 | 0.00 → 0.00 | 9.16 → 10.42 | deal 0.00, ladder 0.00, good 0%, closer look 0.0%, n 591 | reverted: not better by 1 |
| 2026-11-23 | 3 | weekend.candidate_threshold 70 → 72 | 0.00 → 0.00 | 9.16 → 9.16 | deal 0.00, ladder 0.00, good 0%, closer look 0.0%, n 591 | reverted: not better by 1 |
| 2026-11-23 | 4 | rolling_window_days 60 → 75 | 0.00 → 0.00 | 9.16 → 9.16 | deal 0.00, ladder 0.00, good 0%, closer look 0.0%, n 591 | reverted: not better by 1 |
| 2026-11-23 | 5 | dayoff.candidate_threshold 70 → 72 | 0.00 → 0.00 | 9.16 → 9.16 | deal 0.00, ladder 0.00, good 0%, closer look 0.0%, n 591 | reverted: not better by 1 |
| 2026-11-23 | 6 | price_curve.share_2 1.00 → 1.05 | 0.00 → 0.00 | 9.16 → 9.16 | deal 0.00, ladder 0.00, good 0%, closer look 0.0%, n 591 | reverted: not better by 1 |
| 2026-11-23 | 7 | price_curve.share_1 0.75 → 0.80 | 0.00 → 0.00 | 9.16 → 9.16 | deal 0.00, ladder 0.00, good 0%, closer look 0.0%, n 591 | reverted: not better by 1 |
| 2026-11-23 | 8 | rolling_ladder.typical 50 → 55 | 0.00 → 0.00 | 9.16 → 9.16 | deal 0.00, ladder 0.00, good 0%, closer look 0.0%, n 591 | reverted: not better by 1 |
| 2026-11-23 | 9 | weekend.candidate_threshold 70 → 68 | 0.00 → 0.00 | 9.16 → 9.16 | deal 0.00, ladder 0.00, good 0%, closer look 0.0%, n 591 | reverted: not better by 1 |
| 2026-11-23 | 10 | rolling_ladder.typical 50 → 45 | 0.00 → 0.00 | 9.16 → 9.16 | deal 0.00, ladder 0.00, good 0%, closer look 0.0%, n 591 | reverted: not better by 1 |
| 2026-11-23 | 11 | dayoff.candidate_threshold 70 → 68 | 0.00 → 0.00 | 9.16 → 9.16 | deal 0.00, ladder 0.00, good 0%, closer look 0.0%, n 591 | reverted: not better by 1 |
| 2026-11-23 | 12 | price_curve.share_1 0.75 → 0.70 | 0.00 → 0.00 | 9.16 → 9.16 | deal 0.00, ladder 0.00, good 0%, closer look 0.0%, n 591 | reverted: not better by 1 |
| 2026-11-23 | 13 | price_curve.share_2 1.00 → 0.95 | 0.00 → 0.00 | 9.16 → 9.16 | deal 0.00, ladder 0.00, good 0%, closer look 0.0%, n 591 | reverted: not better by 1 |
| 2026-11-23 | 14 | price_curve.share_0 0.60 → 0.55 | 0.00 → 0.00 | 9.16 → 9.16 | deal 0.00, ladder 0.00, good 0%, closer look 0.0%, n 591 | reverted: not better by 1 |
| 2026-11-23 | 15 | rolling_window_days 60 → 45 | 0.00 → 0.00 | 9.16 → 9.16 | deal 0.00, ladder 0.00, good 0%, closer look 0.0%, n 591 | reverted: not better by 1 |
| 2026-11-23 | 16 | rolling_ladder.good 25 → 20 | 0.00 → 0.00 | 9.16 → 7.36 | deal 0.00, ladder 0.00, good 0%, closer look 0.0%, n 591 | reverted: not better by 1 |
| 2026-11-23 | night | 16 trials, 0 kept: no change | 0.00 → 0.00 | 9.16 → 9.16 | hindsight, 15 scan days 2026-11-09 to 2026-11-23 | |
| 2026-11-24 | 1 | price_curve.share_1 0.75 → 0.65 | 27.90 → 27.90 | 33.97 → 33.97 | deal 0.00, ladder 0.56, good 11%, closer look 0.0%, n 542 | reverted: changes no decision up to its bound |
| 2026-11-24 | 2 | rolling_ladder.typical 50 → 40 | 27.90 → 27.90 | 33.97 → 33.97 | deal 0.00, ladder 0.56, good 11%, closer look 0.0%, n 542 | reverted: changes no decision up to its bound |
| 2026-11-24 | 3 | rolling_ladder.good 25 → 20 | 27.90 → 25.20 | 33.97 → 35.85 | deal 0.00, ladder 0.50, good 8%, closer look 0.0%, n 542 | reverted: not better by 1 |
| 2026-11-24 | 4 | price_curve.share_2 1.00 → 0.95 | 27.90 → 27.90 | 33.97 → 33.97 | deal 0.00, ladder 0.56, good 11%, closer look 0.0%, n 542 | reverted: changes no decision up to its bound |
| 2026-11-24 | 5 | rolling_window_days 60 → 30 | 27.90 → 27.90 | 33.97 → 33.97 | deal 0.00, ladder 0.56, good 11%, closer look 0.0%, n 542 | reverted: changes no decision up to its bound |
| 2026-11-24 | 6 | price_curve.share_0 0.60 → 0.50 | 27.90 → 27.90 | 33.97 → 33.97 | deal 0.00, ladder 0.56, good 11%, closer look 0.0%, n 542 | reverted: changes no decision up to its bound |
| 2026-11-24 | 7 | dayoff.candidate_threshold 70 → 60 | 27.90 → 29.05 | 33.97 → 45.78 | deal 0.02, ladder 0.56, good 11%, closer look 0.2%, n 542 | reverted: better by 1.15 but in only 68.0% of 1000 redraws of the days (needs 90%) |
| 2026-11-24 | 8 | weekend.candidate_threshold 70 → 60 | 27.90 → 27.90 | 33.97 → 33.97 | deal 0.00, ladder 0.56, good 11%, closer look 0.0%, n 542 | reverted: changes no decision up to its bound |
| 2026-11-24 | 9 | rolling_ladder.good 25 → 30 | 27.90 → 29.33 | 33.97 → 35.60 | deal 0.00, ladder 0.59, good 15%, closer look 0.0%, n 542 | reverted: better by 1.43 but in only 89.5% of 1000 redraws of the days (needs 90%) |
| 2026-11-24 | 10 | price_curve.share_0 0.60 → 0.70 | 27.90 → 27.90 | 33.97 → 33.97 | deal 0.00, ladder 0.56, good 11%, closer look 0.0%, n 542 | reverted: changes no decision up to its bound |
| 2026-11-24 | 11 | rolling_ladder.typical 50 → 60 | 27.90 → 27.90 | 33.97 → 33.97 | deal 0.00, ladder 0.56, good 11%, closer look 0.0%, n 542 | reverted: changes no decision up to its bound |
| 2026-11-24 | 12 | weekend.candidate_threshold 70 → 80 | 27.90 → 27.90 | 33.97 → 33.97 | deal 0.00, ladder 0.56, good 11%, closer look 0.0%, n 542 | reverted: changes no decision up to its bound |
| 2026-11-24 | 13 | rolling_window_days 60 → 90 | 27.90 → 27.90 | 33.97 → 33.97 | deal 0.00, ladder 0.56, good 11%, closer look 0.0%, n 542 | reverted: changes no decision up to its bound |
| 2026-11-24 | 14 | price_curve.share_1 0.75 → 0.85 | 27.90 → 29.05 | 33.97 → 36.30 | deal 0.02, ladder 0.56, good 11%, closer look 0.2%, n 542 | reverted: better by 1.15 but in only 68.0% of 1000 redraws of the days (needs 90%) |
| 2026-11-24 | 15 | price_curve.share_2 1.00 → 1.05 | 27.90 → 27.90 | 33.97 → 33.97 | deal 0.00, ladder 0.56, good 11%, closer look 0.0%, n 542 | reverted: changes no decision up to its bound |
| 2026-11-24 | 16 | dayoff.candidate_threshold 70 → 80 | 27.90 → 27.90 | 33.97 → 33.97 | deal 0.00, ladder 0.56, good 11%, closer look 0.0%, n 542 | reverted: changes no decision up to its bound |
| 2026-11-24 | night | 16 trials, 0 kept: no change | 27.90 → 27.90 | 33.97 → 33.97 | hindsight, 15 scan days 2026-11-09 to 2026-11-23 | |
| 2026-11-25 | 1 | price_curve.share_1 0.75 → 0.85 | 29.24 → 31.03 | 42.38 → 60.50 | deal 0.04, ladder 0.58, good 13%, closer look 0.3%, n 669 | kept: better by 1.79 in 90.6% of 1000 redraws |
| 2026-11-25 | 2 | rolling_ladder.typical 50 → 55 | 31.03 → 34.33 | 60.50 → 65.62 | deal 0.10, ladder 0.58, good 13%, closer look 0.9%, n 669 | reverted: better by 3.30 but in only 65.1% of 1000 redraws of the days (needs 90%) |
| 2026-11-25 | 3 | rolling_ladder.good 25 → 30 | 31.03 → 32.56 | 60.50 → 61.83 | deal 0.04, ladder 0.62, good 17%, closer look 0.3%, n 669 | kept: better by 1.53 in 92.2% of 1000 redraws |
| 2026-11-25 | 4 | price_curve.share_2 1.00 → 1.05 | 32.56 → 32.56 | 61.83 → 61.83 | deal 0.04, ladder 0.62, good 17%, closer look 0.3%, n 669 | reverted: changes no decision up to its bound |
| 2026-11-25 | 5 | rolling_window_days 60 → 90 | 32.56 → 32.56 | 61.83 → 61.83 | deal 0.04, ladder 0.62, good 17%, closer look 0.3%, n 669 | reverted: changes no decision up to its bound |
| 2026-11-25 | 6 | price_curve.share_0 0.60 → 0.65 | 32.56 → 35.85 | 61.83 → 67.94 | deal 0.10, ladder 0.62, good 17%, closer look 0.9%, n 669 | reverted: better by 3.29 but in only 65.1% of 1000 redraws of the days (needs 90%) |
| 2026-11-25 | 7 | dayoff.candidate_threshold 70 → 72 | 32.56 → 30.77 | 61.83 → 56.01 | deal 0.00, ladder 0.62, good 17%, closer look 0.0%, n 669 | reverted: guardrail: trips sent for a closer look 0.0%, band 0.5% to 3.0% |
| 2026-11-25 | 8 | weekend.candidate_threshold 70 → 80 | 32.56 → 32.56 | 61.83 → 61.83 | deal 0.04, ladder 0.62, good 17%, closer look 0.3%, n 669 | reverted: changes no decision up to its bound |
| 2026-11-25 | 9 | rolling_ladder.typical 50 → 45 | 32.56 → 31.68 | 61.83 → 58.37 | deal 0.02, ladder 0.62, good 17%, closer look 0.1%, n 669 | reverted: guardrail: trips sent for a closer look 0.1%, band 0.5% to 3.0% |
| 2026-11-25 | 10 | price_curve.share_1 0.85 → 0.80 | 32.56 → 30.77 | 61.83 → 51.53 | deal 0.00, ladder 0.62, good 17%, closer look 0.0%, n 669 | reverted: guardrail: trips sent for a closer look 0.0%, band 0.5% to 3.0% |
| 2026-11-25 | 11 | rolling_window_days 60 → 30 | 32.56 → 32.56 | 61.83 → 61.83 | deal 0.04, ladder 0.62, good 17%, closer look 0.3%, n 669 | reverted: changes no decision up to its bound |
| 2026-11-25 | 12 | rolling_ladder.good 30 → 35 | 32.56 → 34.58 | 61.83 → 62.40 | deal 0.04, ladder 0.66, good 21%, closer look 0.3%, n 669 | kept: better by 2.02 in 100.0% of 1000 redraws |
| 2026-11-25 | 13 | price_curve.share_0 0.60 → 0.65 | 34.58 → 37.88 | 62.40 → 68.51 | deal 0.10, ladder 0.66, good 21%, closer look 0.9%, n 669 | reverted: better by 3.30 but in only 65.1% of 1000 redraws of the days (needs 90%) |
| 2026-11-25 | 14 | price_curve.share_2 1.00 → 1.05 | 34.58 → 34.58 | 62.40 → 62.40 | deal 0.04, ladder 0.66, good 21%, closer look 0.3%, n 669 | reverted: changes no decision up to its bound |
| 2026-11-25 | 15 | dayoff.candidate_threshold 70 → 72 | 34.58 → 32.79 | 62.40 → 56.58 | deal 0.00, ladder 0.66, good 21%, closer look 0.0%, n 669 | reverted: guardrail: trips sent for a closer look 0.0%, band 0.5% to 3.0% |
| 2026-11-25 | 16 | weekend.candidate_threshold 70 → 80 | 34.58 → 34.58 | 62.40 → 62.40 | deal 0.04, ladder 0.66, good 21%, closer look 0.3%, n 669 | reverted: changes no decision up to its bound |
| 2026-11-25 | night | 16 trials, 3 kept: live on main | 29.24 → 34.58 | 42.38 → 62.40 | hindsight, 17 scan days 2026-11-09 to 2026-11-25 | |
| 2026-11-26 | 1 | rolling_window_days 60 → 90 | 35.08 → 35.08 | 60.37 → 60.37 | deal 0.04, ladder 0.66, good 22%, closer look 0.3%, n 592 | reverted: changes no decision up to its bound |
| 2026-11-26 | 2 | rolling_ladder.typical 50 → 55 | 35.08 → 38.57 | 60.37 → 65.36 | deal 0.11, ladder 0.66, good 22%, closer look 1.0%, n 592 | reverted: better by 3.49 but in only 67.9% of 1000 redraws of the days (needs 90%) |
| 2026-11-26 | 3 | dayoff.candidate_threshold 70 → 68 | 35.08 → 38.57 | 60.37 → 67.47 | deal 0.11, ladder 0.66, good 22%, closer look 1.0%, n 592 | reverted: better by 3.49 but in only 67.9% of 1000 redraws of the days (needs 90%) |
| 2026-11-26 | 4 | price_curve.share_0 0.60 → 0.65 | 35.08 → 38.57 | 60.37 → 66.22 | deal 0.11, ladder 0.66, good 22%, closer look 1.0%, n 592 | reverted: better by 3.49 but in only 67.9% of 1000 redraws of the days (needs 90%) |
| 2026-11-26 | 5 | price_curve.share_2 1.00 → 0.95 | 35.08 → 35.08 | 60.37 → 60.37 | deal 0.04, ladder 0.66, good 22%, closer look 0.3%, n 592 | reverted: changes no decision up to its bound |
| 2026-11-26 | 6 | weekend.candidate_threshold 70 → 62 | 35.08 → 36.88 | 60.37 → 60.92 | deal 0.07, ladder 0.66, good 22%, closer look 0.7%, n 592 | reverted: better by 1.80 but in only 65.1% of 1000 redraws of the days (needs 90%) |
| 2026-11-26 | 7 | rolling_ladder.good 35 → 30 | 35.08 → 33.12 | 60.37 → 60.17 | deal 0.04, ladder 0.62, good 18%, closer look 0.3%, n 592 | reverted: not better by 1 |
| 2026-11-26 | 8 | price_curve.share_1 0.85 → 0.80 | 35.08 → 33.16 | 60.37 → 50.08 | deal 0.00, ladder 0.66, good 22%, closer look 0.0%, n 592 | reverted: guardrail: trips sent for a closer look 0.0%, band 0.5% to 3.0% |
| 2026-11-26 | 9 | price_curve.share_0 0.60 → 0.55 | 35.08 → 34.13 | 60.37 → 56.08 | deal 0.02, ladder 0.66, good 22%, closer look 0.2%, n 592 | reverted: guardrail: trips sent for a closer look 0.2%, band 0.5% to 3.0% |
| 2026-11-26 | 10 | rolling_window_days 60 → 30 | 35.08 → 35.08 | 60.37 → 60.37 | deal 0.04, ladder 0.66, good 22%, closer look 0.3%, n 592 | reverted: changes no decision up to its bound |
| 2026-11-26 | 11 | dayoff.candidate_threshold 70 → 72 | 35.08 → 33.16 | 60.37 → 53.99 | deal 0.00, ladder 0.66, good 22%, closer look 0.0%, n 592 | reverted: guardrail: trips sent for a closer look 0.0%, band 0.5% to 3.0% |
| 2026-11-26 | 12 | weekend.candidate_threshold 70 → 80 | 35.08 → 35.08 | 60.37 → 60.37 | deal 0.04, ladder 0.66, good 22%, closer look 0.3%, n 592 | reverted: changes no decision up to its bound |
| 2026-11-26 | 13 | rolling_ladder.typical 50 → 45 | 35.08 → 34.13 | 60.37 → 56.08 | deal 0.02, ladder 0.66, good 22%, closer look 0.2%, n 592 | reverted: guardrail: trips sent for a closer look 0.2%, band 0.5% to 3.0% |
| 2026-11-26 | 14 | price_curve.share_2 1.00 → 1.05 | 35.08 → 35.08 | 60.37 → 60.37 | deal 0.04, ladder 0.66, good 22%, closer look 0.3%, n 592 | reverted: changes no decision up to its bound |
| 2026-11-26 | night | 14 trials, 0 kept: no change | 35.08 → 35.08 | 60.37 → 60.37 | hindsight, 18 scan days 2026-11-09 to 2026-11-26 | |
| 2026-11-27 | 1 | price_curve.share_0 0.60 → 0.55 | 34.45 → 33.61 | 62.05 → 57.57 | deal 0.02, ladder 0.65, good 23%, closer look 0.1%, n 668 | reverted: guardrail: trips sent for a closer look 0.1%, band 0.5% to 3.0% |
| 2026-11-27 | 2 | rolling_window_days 60 → 30 | 34.45 → 34.45 | 62.05 → 62.05 | deal 0.03, ladder 0.65, good 23%, closer look 0.3%, n 668 | reverted: changes no decision up to its bound |
| 2026-11-27 | 3 | dayoff.candidate_threshold 70 → 72 | 34.45 → 32.74 | 62.05 → 54.28 | deal 0.00, ladder 0.65, good 23%, closer look 0.0%, n 668 | reverted: guardrail: trips sent for a closer look 0.0%, band 0.5% to 3.0% |
| 2026-11-27 | 4 | price_curve.share_1 0.85 → 0.80 | 34.45 → 32.74 | 62.05 → 49.70 | deal 0.00, ladder 0.65, good 23%, closer look 0.0%, n 668 | reverted: guardrail: trips sent for a closer look 0.0%, band 0.5% to 3.0% |
| 2026-11-27 | 5 | weekend.candidate_threshold 70 → 62 | 34.45 → 36.06 | 62.05 → 62.56 | deal 0.07, ladder 0.65, good 23%, closer look 0.6%, n 668 | reverted: better by 1.61 but in only 63.5% of 1000 redraws of the days (needs 90%) |
| 2026-11-27 | 6 | rolling_ladder.typical 50 → 55 | 34.45 → 37.59 | 62.05 → 67.82 | deal 0.10, ladder 0.65, good 23%, closer look 0.9%, n 668 | reverted: better by 3.14 but in only 65.8% of 1000 redraws of the days (needs 90%) |
| 2026-11-27 | 7 | rolling_ladder.good 35 → 30 | 34.45 → 32.91 | 62.05 → 61.92 | deal 0.03, ladder 0.62, good 19%, closer look 0.3%, n 668 | reverted: not better by 1 |
| 2026-11-27 | 8 | price_curve.share_2 1.00 → 1.05 | 34.45 → 34.45 | 62.05 → 62.05 | deal 0.03, ladder 0.65, good 23%, closer look 0.3%, n 668 | reverted: changes no decision up to its bound |
| 2026-11-27 | 9 | price_curve.share_2 1.00 → 0.95 | 34.45 → 34.45 | 62.05 → 62.05 | deal 0.03, ladder 0.65, good 23%, closer look 0.3%, n 668 | reverted: changes no decision up to its bound |
| 2026-11-27 | 10 | price_curve.share_0 0.60 → 0.65 | 34.45 → 38.33 | 62.05 → 68.58 | deal 0.11, ladder 0.65, good 23%, closer look 1.1%, n 668 | kept: better by 3.88 in 91.6% of 1000 redraws |
| 2026-11-27 | 11 | dayoff.candidate_threshold 70 → 72 | 38.33 → 34.45 | 68.58 → 59.92 | deal 0.03, ladder 0.65, good 23%, closer look 0.3%, n 668 | reverted: guardrail: trips sent for a closer look 0.3%, band 0.5% to 3.0% |
| 2026-11-27 | 12 | rolling_window_days 60 → 30 | 38.33 → 38.33 | 68.58 → 68.58 | deal 0.11, ladder 0.65, good 23%, closer look 1.1%, n 668 | reverted: changes no decision up to its bound |
| 2026-11-27 | 13 | price_curve.share_1 0.85 → 0.80 | 38.33 → 33.61 | 68.58 → 54.28 | deal 0.02, ladder 0.65, good 23%, closer look 0.1%, n 668 | reverted: guardrail: trips sent for a closer look 0.1%, band 0.5% to 3.0% |
| 2026-11-27 | 14 | rolling_ladder.typical 50 → 55 | 38.33 → 39.75 | 68.58 → 71.41 | deal 0.14, ladder 0.65, good 23%, closer look 1.4%, n 668 | kept: better by 1.42 in 90.0% of 1000 redraws |
| 2026-11-27 | 15 | rolling_ladder.good 35 → 30 | 39.75 → 38.22 | 71.41 → 71.28 | deal 0.14, ladder 0.62, good 19%, closer look 1.4%, n 668 | reverted: not better by 1 |
| 2026-11-27 | 16 | weekend.candidate_threshold 70 → 80 | 39.75 → 39.75 | 71.41 → 71.41 | deal 0.14, ladder 0.65, good 23%, closer look 1.4%, n 668 | reverted: changes no decision up to its bound |
| 2026-11-27 | night | 16 trials, 2 kept: live on main | 34.45 → 39.75 | 62.05 → 71.41 | hindsight, 19 scan days 2026-11-09 to 2026-11-27 | |
| 2026-11-28 | 1 | price_curve.share_0 0.65 → 0.70 | 39.75 → 46.44 | 69.77 → 73.67 | deal 0.27, ladder 0.65, good 23%, closer look 3.0%, n 668 | kept: better by 6.69 in 100.0% of 1000 redraws |
| 2026-11-28 | 2 | rolling_window_days 60 → 90 | 46.44 → 46.44 | 73.67 → 73.67 | deal 0.27, ladder 0.65, good 23%, closer look 3.0%, n 668 | reverted: changes no decision up to its bound |
| 2026-11-28 | 3 | weekend.candidate_threshold 70 → 66 | 46.44 → 47.48 | 73.67 → 73.91 | deal 0.29, ladder 0.65, good 23%, closer look 3.3%, n 668 | reverted: guardrail: trips sent for a closer look 3.3%, band 0.5% to 3.0% |
| 2026-11-28 | 4 | price_curve.share_2 1.00 → 0.95 | 46.44 → 46.44 | 73.67 → 73.67 | deal 0.27, ladder 0.65, good 23%, closer look 3.0%, n 668 | reverted: changes no decision up to its bound |
| 2026-11-28 | 5 | dayoff.candidate_threshold 70 → 68 | 46.44 → 50.39 | 73.67 → 76.75 | deal 0.35, ladder 0.65, good 23%, closer look 5.2%, n 668 | reverted: guardrail: trips sent for a closer look 5.2%, band 0.5% to 3.0% |
| 2026-11-28 | 6 | rolling_ladder.good 35 → 30 | 46.44 → 44.91 | 73.67 → 73.53 | deal 0.27, ladder 0.62, good 19%, closer look 3.0%, n 668 | reverted: not better by 1 |
| 2026-11-28 | 7 | rolling_ladder.typical 55 → 60 | 46.44 → 50.23 | 73.67 → 77.34 | deal 0.35, ladder 0.65, good 23%, closer look 5.4%, n 668 | reverted: guardrail: trips sent for a closer look 5.4%, band 0.5% to 3.0% |
| 2026-11-28 | 8 | price_curve.share_1 0.85 → 0.80 | 46.44 → 36.84 | 73.67 → 66.97 | deal 0.08, ladder 0.65, good 23%, closer look 0.8%, n 668 | reverted: not better by 1 |
| 2026-11-28 | 9 | dayoff.candidate_threshold 70 → 72 | 46.44 → 39.05 | 73.67 → 71.53 | deal 0.13, ladder 0.65, good 23%, closer look 1.2%, n 668 | reverted: not better by 1 |
| 2026-11-28 | 10 | rolling_ladder.typical 55 → 50 | 46.44 → 39.75 | 73.67 → 70.38 | deal 0.14, ladder 0.65, good 23%, closer look 1.4%, n 668 | reverted: not better by 1 |
| 2026-11-28 | 11 | price_curve.share_2 1.00 → 1.05 | 46.44 → 46.44 | 73.67 → 73.67 | deal 0.27, ladder 0.65, good 23%, closer look 3.0%, n 668 | reverted: changes no decision up to its bound |
| 2026-11-28 | 12 | rolling_window_days 60 → 30 | 46.44 → 46.44 | 73.67 → 73.67 | deal 0.27, ladder 0.65, good 23%, closer look 3.0%, n 668 | reverted: changes no decision up to its bound |
| 2026-11-28 | 13 | weekend.candidate_threshold 70 → 80 | 46.44 → 46.44 | 73.67 → 73.42 | deal 0.27, ladder 0.65, good 23%, closer look 3.0%, n 668 | reverted: changes no decision up to its bound |
| 2026-11-28 | night | 13 trials, 1 kept: live on main | 39.75 → 46.44 | 69.77 → 73.67 | hindsight, 20 scan days 2026-11-09 to 2026-11-28 | |
| 2026-11-29 | 1 | rolling_ladder.typical 55 → 60 | 64.35 → 66.23 | 65.54 → 71.51 | deal 0.57, ladder 0.76, good 32%, closer look 11.4%, n 640 | reverted: guardrail: trips sent for a closer look 11.4%, band 0.5% to 3.0% |
| 2026-11-29 | 2 | rolling_window_days 60 → 30 | 64.35 → 64.35 | 65.54 → 65.54 | deal 0.53, ladder 0.76, good 32%, closer look 8.6%, n 640 | reverted: changes no decision up to its bound |
| 2026-11-29 | 3 | dayoff.candidate_threshold 70 → 68 | 64.35 → 66.89 | 65.54 → 69.73 | deal 0.58, ladder 0.76, good 32%, closer look 11.6%, n 640 | reverted: guardrail: trips sent for a closer look 11.6%, band 0.5% to 3.0% |
| 2026-11-29 | 4 | rolling_ladder.good 35 → 30 | 64.35 → 63.90 | 65.54 → 65.15 | deal 0.53, ladder 0.75, good 29%, closer look 8.6%, n 640 | reverted: not better by 1 |
| 2026-11-29 | 5 | weekend.candidate_threshold 70 → 72 | 64.35 → 64.07 | 65.54 → 65.54 | deal 0.52, ladder 0.76, good 32%, closer look 8.4%, n 640 | reverted: not better by 1 |
| 2026-11-29 | 6 | price_curve.share_1 0.85 → 0.80 | 64.35 → 55.30 | 65.54 → 58.56 | deal 0.35, ladder 0.76, good 32%, closer look 4.4%, n 640 | reverted: not better by 1 |
| 2026-11-29 | 7 | price_curve.share_2 1.00 → 1.05 | 64.35 → 64.35 | 65.54 → 65.54 | deal 0.53, ladder 0.76, good 32%, closer look 8.6%, n 640 | reverted: changes no decision up to its bound |
| 2026-11-29 | 8 | price_curve.share_0 0.70 → 0.65 | 64.35 → 59.55 | 65.54 → 59.84 | deal 0.43, ladder 0.76, good 32%, closer look 6.2%, n 640 | reverted: not better by 1 |
| 2026-11-29 | 9 | weekend.candidate_threshold 70 → 66 | 64.35 → 64.91 | 65.54 → 66.00 | deal 0.54, ladder 0.76, good 32%, closer look 8.9%, n 640 | reverted: guardrail: trips sent for a closer look 8.9%, band 0.5% to 3.0% |
| 2026-11-29 | 10 | rolling_window_days 60 → 90 | 64.35 → 64.35 | 65.54 → 65.54 | deal 0.53, ladder 0.76, good 32%, closer look 8.6%, n 640 | reverted: changes no decision up to its bound |
| 2026-11-29 | 11 | dayoff.candidate_threshold 70 → 72 | 64.35 → 59.55 | 65.54 → 62.77 | deal 0.43, ladder 0.76, good 32%, closer look 6.2%, n 640 | reverted: not better by 1 |
| 2026-11-29 | 12 | price_curve.share_2 1.00 → 0.95 | 64.35 → 64.35 | 65.54 → 65.54 | deal 0.53, ladder 0.76, good 32%, closer look 8.6%, n 640 | reverted: changes no decision up to its bound |
| 2026-11-29 | 13 | rolling_ladder.typical 55 → 50 | 64.35 → 58.81 | 65.54 → 62.21 | deal 0.42, ladder 0.76, good 32%, closer look 5.9%, n 640 | reverted: not better by 1 |
| 2026-11-29 | night | 13 trials, 0 kept: no change | 64.35 → 64.35 | 65.54 → 65.54 | hindsight, 21 scan days 2026-11-09 to 2026-11-29 | |
| 2026-11-30 | 1 | rolling_window_days 60 → 30 | 64.44 → 64.44 | 65.78 → 65.78 | deal 0.51, ladder 0.78, good 35%, closer look 8.7%, n 745 | reverted: changes no decision up to its bound |
| 2026-11-30 | 2 | rolling_ladder.typical 55 → 60 | 64.44 → 67.01 | 65.78 → 70.92 | deal 0.56, ladder 0.78, good 35%, closer look 11.9%, n 745 | reverted: guardrail: trips sent for a closer look 11.9%, band 0.5% to 3.0% |
| 2026-11-30 | 3 | dayoff.candidate_threshold 70 → 72 | 64.44 → 60.41 | 65.78 → 64.28 | deal 0.43, ladder 0.78, good 35%, closer look 6.3%, n 745 | reverted: not better by 1 |
| 2026-11-30 | 4 | price_curve.share_0 0.70 → 0.65 | 64.44 → 59.63 | 65.78 → 61.46 | deal 0.41, ladder 0.78, good 35%, closer look 6.2%, n 745 | reverted: not better by 1 |
| 2026-11-30 | 5 | rolling_ladder.good 35 → 30 | 64.44 → 63.87 | 65.78 → 65.33 | deal 0.51, ladder 0.77, good 31%, closer look 8.7%, n 745 | reverted: not better by 1 |
| 2026-11-30 | 6 | price_curve.share_1 0.85 → 0.80 | 64.44 → 56.52 | 65.78 → 59.06 | deal 0.35, ladder 0.78, good 35%, closer look 4.6%, n 745 | reverted: not better by 1 |
| 2026-11-30 | 7 | weekend.candidate_threshold 70 → 66 | 64.44 → 64.92 | 65.78 → 66.37 | deal 0.52, ladder 0.78, good 35%, closer look 9.0%, n 745 | reverted: guardrail: trips sent for a closer look 9.0%, band 0.5% to 3.0% |
| 2026-11-30 | 8 | price_curve.share_2 1.00 → 0.95 | 64.44 → 64.44 | 65.78 → 65.78 | deal 0.51, ladder 0.78, good 35%, closer look 8.7%, n 745 | reverted: changes no decision up to its bound |
| 2026-11-30 | 9 | rolling_ladder.typical 55 → 50 | 64.44 → 59.78 | 65.78 → 63.61 | deal 0.42, ladder 0.78, good 35%, closer look 6.0%, n 745 | reverted: not better by 1 |
| 2026-11-30 | 10 | dayoff.candidate_threshold 70 → 68 | 64.44 → 67.16 | 65.78 → 69.53 | deal 0.56, ladder 0.78, good 35%, closer look 11.8%, n 745 | reverted: guardrail: trips sent for a closer look 11.8%, band 0.5% to 3.0% |
| 2026-11-30 | 11 | rolling_window_days 60 → 90 | 64.44 → 64.44 | 65.78 → 65.78 | deal 0.51, ladder 0.78, good 35%, closer look 8.7%, n 745 | reverted: changes no decision up to its bound |
| 2026-11-30 | 12 | price_curve.share_2 1.00 → 1.05 | 64.44 → 64.44 | 65.78 → 65.78 | deal 0.51, ladder 0.78, good 35%, closer look 8.7%, n 745 | reverted: changes no decision up to its bound |
| 2026-11-30 | 13 | weekend.candidate_threshold 70 → 72 | 64.44 → 64.20 | 65.78 → 65.78 | deal 0.50, ladder 0.78, good 35%, closer look 8.6%, n 745 | reverted: not better by 1 |
| 2026-11-30 | night | 13 trials, 0 kept: no change | 64.44 → 64.44 | 65.78 → 65.78 | hindsight, 22 scan days 2026-11-09 to 2026-11-30 | |
| 2026-12-01 | 1 | rolling_window_days 60 → 90 | 65.79 → 65.79 | 74.22 → 74.22 | deal 0.52, ladder 0.79, good 37%, closer look 9.2%, n 727 | reverted: changes no decision up to its bound |
| 2026-12-01 | 2 | price_curve.share_0 0.70 → 0.65 | 65.79 → 61.09 | 74.22 → 71.11 | deal 0.43, ladder 0.79, good 37%, closer look 6.6%, n 727 | reverted: not better by 1 |
| 2026-12-01 | 3 | rolling_ladder.typical 55 → 50 | 65.79 → 61.56 | 74.22 → 72.93 | deal 0.44, ladder 0.79, good 37%, closer look 6.6%, n 727 | reverted: not better by 1 |
| 2026-12-01 | 4 | weekend.candidate_threshold 70 → 72 | 65.79 → 65.55 | 74.22 → 74.22 | deal 0.52, ladder 0.79, good 37%, closer look 9.1%, n 727 | reverted: not better by 1 |
| 2026-12-01 | 5 | price_curve.share_1 0.85 → 0.80 | 65.79 → 58.78 | 74.22 → 66.78 | deal 0.38, ladder 0.79, good 37%, closer look 5.2%, n 727 | reverted: not better by 1 |
| 2026-12-01 | 6 | price_curve.share_2 1.00 → 0.95 | 65.79 → 65.79 | 74.22 → 74.22 | deal 0.52, ladder 0.79, good 37%, closer look 9.2%, n 727 | reverted: changes no decision up to its bound |
| 2026-12-01 | 7 | dayoff.candidate_threshold 70 → 68 | 65.79 → 68.59 | 74.22 → 76.94 | deal 0.58, ladder 0.79, good 37%, closer look 12.5%, n 727 | reverted: guardrail: trips sent for a closer look 12.5%, band 0.5% to 3.0% |
| 2026-12-01 | 8 | rolling_ladder.good 35 → 30 | 65.79 → 65.64 | 74.22 → 73.94 | deal 0.52, ladder 0.79, good 34%, closer look 9.2%, n 727 | reverted: not better by 1 |
| 2026-12-01 | 9 | rolling_window_days 60 → 30 | 65.79 → 65.79 | 74.22 → 74.22 | deal 0.52, ladder 0.79, good 37%, closer look 9.2%, n 727 | reverted: changes no decision up to its bound |
| 2026-12-01 | 10 | weekend.candidate_threshold 70 → 66 | 65.79 → 66.25 | 74.22 → 74.59 | deal 0.53, ladder 0.79, good 37%, closer look 9.5%, n 727 | reverted: guardrail: trips sent for a closer look 9.5%, band 0.5% to 3.0% |
| 2026-12-01 | 11 | price_curve.share_2 1.00 → 1.05 | 65.79 → 65.79 | 74.22 → 74.22 | deal 0.52, ladder 0.79, good 37%, closer look 9.2%, n 727 | reverted: changes no decision up to its bound |
| 2026-12-01 | 12 | dayoff.candidate_threshold 70 → 72 | 65.79 → 62.45 | 74.22 → 72.93 | deal 0.46, ladder 0.79, good 37%, closer look 7.0%, n 727 | reverted: not better by 1 |
| 2026-12-01 | 13 | rolling_ladder.typical 55 → 60 | 65.79 → 68.62 | 74.22 → 77.26 | deal 0.58, ladder 0.79, good 37%, closer look 12.8%, n 727 | reverted: guardrail: trips sent for a closer look 12.8%, band 0.5% to 3.0% |
| 2026-12-01 | night | 13 trials, 0 kept: no change | 65.79 → 65.79 | 74.22 → 74.22 | hindsight, 23 scan days 2026-11-09 to 2026-12-01 | |
| 2026-12-02 | 1 | price_curve.share_0 0.70 → 0.65 | 65.79 → 61.09 | 71.60 → 67.81 | deal 0.43, ladder 0.79, good 37%, closer look 6.6%, n 727 | reverted: not better by 1 |
| 2026-12-02 | 2 | dayoff.candidate_threshold 70 → 68 | 65.79 → 68.59 | 71.60 → 75.07 | deal 0.58, ladder 0.79, good 37%, closer look 12.5%, n 727 | reverted: guardrail: trips sent for a closer look 12.5%, band 0.5% to 3.0% |
| 2026-12-02 | 3 | rolling_ladder.typical 55 → 60 | 65.79 → 68.62 | 71.60 → 74.22 | deal 0.58, ladder 0.79, good 37%, closer look 12.8%, n 727 | reverted: guardrail: trips sent for a closer look 12.8%, band 0.5% to 3.0% |
| 2026-12-02 | 4 | rolling_ladder.good 35 → 30 | 65.79 → 65.64 | 71.60 → 71.11 | deal 0.52, ladder 0.79, good 34%, closer look 9.2%, n 727 | reverted: not better by 1 |
| 2026-12-02 | 5 | price_curve.share_2 1.00 → 0.95 | 65.79 → 65.79 | 71.60 → 71.60 | deal 0.52, ladder 0.79, good 37%, closer look 9.2%, n 727 | reverted: changes no decision up to its bound |
| 2026-12-02 | 6 | price_curve.share_1 0.85 → 0.80 | 65.79 → 58.78 | 71.60 → 64.35 | deal 0.38, ladder 0.79, good 37%, closer look 5.2%, n 727 | reverted: not better by 1 |
| 2026-12-02 | 7 | rolling_window_days 60 → 30 | 65.79 → 65.79 | 71.60 → 71.60 | deal 0.52, ladder 0.79, good 37%, closer look 9.2%, n 727 | reverted: changes no decision up to its bound |
| 2026-12-02 | 8 | weekend.candidate_threshold 70 → 66 | 65.79 → 66.25 | 71.60 → 71.95 | deal 0.53, ladder 0.79, good 37%, closer look 9.5%, n 727 | reverted: guardrail: trips sent for a closer look 9.5%, band 0.5% to 3.0% |
| 2026-12-02 | 9 | price_curve.share_2 1.00 → 1.05 | 65.79 → 65.79 | 71.60 → 71.60 | deal 0.52, ladder 0.79, good 37%, closer look 9.2%, n 727 | reverted: changes no decision up to its bound |
| 2026-12-02 | 10 | rolling_ladder.typical 55 → 50 | 65.79 → 61.56 | 71.60 → 70.33 | deal 0.44, ladder 0.79, good 37%, closer look 6.6%, n 727 | reverted: not better by 1 |
| 2026-12-02 | 11 | weekend.candidate_threshold 70 → 72 | 65.79 → 65.55 | 71.60 → 71.60 | deal 0.52, ladder 0.79, good 37%, closer look 9.1%, n 727 | reverted: not better by 1 |
| 2026-12-02 | 12 | rolling_window_days 60 → 90 | 65.79 → 65.79 | 71.60 → 71.60 | deal 0.52, ladder 0.79, good 37%, closer look 9.2%, n 727 | reverted: changes no decision up to its bound |
| 2026-12-02 | 13 | dayoff.candidate_threshold 70 → 72 | 65.79 → 62.45 | 71.60 → 69.93 | deal 0.46, ladder 0.79, good 37%, closer look 7.0%, n 727 | reverted: not better by 1 |
| 2026-12-02 | night | 13 trials, 0 kept: no change | 65.79 → 65.79 | 71.60 → 71.60 | hindsight, 24 scan days 2026-11-09 to 2026-12-02 | |
| 2026-12-03 | 1 | price_curve.share_1 0.85 → 0.80 | 66.39 → 59.17 | 70.87 → 63.97 | deal 0.40, ladder 0.79, good 39%, closer look 5.6%, n 810 | reverted: not better by 1 |
| 2026-12-03 | 2 | dayoff.candidate_threshold 70 → 72 | 66.39 → 63.28 | 70.87 → 68.74 | deal 0.48, ladder 0.79, good 39%, closer look 7.8%, n 810 | reverted: not better by 1 |
| 2026-12-03 | 3 | rolling_window_days 60 → 30 | 66.39 → 66.39 | 70.87 → 70.87 | deal 0.54, ladder 0.79, good 39%, closer look 10.1%, n 810 | reverted: changes no decision up to its bound |
| 2026-12-03 | 4 | rolling_ladder.typical 55 → 50 | 66.39 → 62.27 | 70.87 → 69.56 | deal 0.46, ladder 0.79, good 39%, closer look 7.3%, n 810 | reverted: not better by 1 |
| 2026-12-03 | 5 | price_curve.share_2 1.00 → 1.05 | 66.39 → 66.39 | 70.87 → 70.87 | deal 0.54, ladder 0.79, good 39%, closer look 10.1%, n 810 | reverted: changes no decision up to its bound |
| 2026-12-03 | 6 | price_curve.share_0 0.70 → 0.65 | 66.39 → 61.86 | 70.87 → 66.02 | deal 0.45, ladder 0.79, good 39%, closer look 7.3%, n 810 | reverted: not better by 1 |
| 2026-12-03 | 7 | rolling_ladder.good 35 → 30 | 66.39 → 66.48 | 70.87 → 71.06 | deal 0.54, ladder 0.79, good 35%, closer look 10.1%, n 810 | reverted: not better by 1 |
| 2026-12-03 | 8 | weekend.candidate_threshold 70 → 72 | 66.39 → 66.18 | 70.87 → 70.87 | deal 0.54, ladder 0.79, good 39%, closer look 10.0%, n 810 | reverted: not better by 1 |
| 2026-12-03 | 9 | dayoff.candidate_threshold 70 → 68 | 66.39 → 69.26 | 70.87 → 73.54 | deal 0.60, ladder 0.79, good 39%, closer look 13.5%, n 810 | reverted: guardrail: trips sent for a closer look 13.5%, band 0.5% to 3.0% |
| 2026-12-03 | 10 | rolling_window_days 60 → 90 | 66.39 → 66.39 | 70.87 → 70.87 | deal 0.54, ladder 0.79, good 39%, closer look 10.1%, n 810 | reverted: changes no decision up to its bound |
| 2026-12-03 | 11 | rolling_ladder.typical 55 → 60 | 66.39 → 69.43 | 70.87 → 72.66 | deal 0.60, ladder 0.79, good 39%, closer look 13.8%, n 810 | reverted: guardrail: trips sent for a closer look 13.8%, band 0.5% to 3.0% |
| 2026-12-03 | 12 | weekend.candidate_threshold 70 → 66 | 66.39 → 66.79 | 70.87 → 71.23 | deal 0.55, ladder 0.79, good 39%, closer look 10.4%, n 810 | reverted: guardrail: trips sent for a closer look 10.4%, band 0.5% to 3.0% |
| 2026-12-03 | 13 | price_curve.share_2 1.00 → 0.95 | 66.39 → 66.39 | 70.87 → 70.87 | deal 0.54, ladder 0.79, good 39%, closer look 10.1%, n 810 | reverted: changes no decision up to its bound |
| 2026-12-03 | night | 13 trials, 0 kept: no change | 66.39 → 66.39 | 70.87 → 70.87 | hindsight, 25 scan days 2026-11-09 to 2026-12-03 | |
| 2026-12-04 | 1 | price_curve.share_2 1.00 → 0.95 | 67.05 → 67.05 | 72.36 → 72.36 | deal 0.54, ladder 0.80, good 40%, closer look 10.7%, n 778 | reverted: changes no decision up to its bound |
| 2026-12-04 | 2 | price_curve.share_1 0.85 → 0.80 | 67.05 → 59.95 | 72.36 → 65.42 | deal 0.40, ladder 0.80, good 40%, closer look 5.9%, n 778 | reverted: not better by 1 |
| 2026-12-04 | 3 | rolling_window_days 60 → 90 | 67.05 → 67.05 | 72.36 → 72.36 | deal 0.54, ladder 0.80, good 40%, closer look 10.7%, n 778 | reverted: changes no decision up to its bound |
| 2026-12-04 | 4 | rolling_ladder.typical 55 → 60 | 67.05 → 70.50 | 72.36 → 73.47 | deal 0.61, ladder 0.80, good 40%, closer look 14.6%, n 778 | reverted: guardrail: trips sent for a closer look 14.6%, band 0.5% to 3.0% |
| 2026-12-04 | 5 | weekend.candidate_threshold 70 → 66 | 67.05 → 67.25 | 72.36 → 72.36 | deal 0.55, ladder 0.80, good 40%, closer look 10.8%, n 778 | reverted: guardrail: trips sent for a closer look 10.8%, band 0.5% to 3.0% |
| 2026-12-04 | 6 | dayoff.candidate_threshold 70 → 68 | 67.05 → 70.19 | 72.36 → 74.71 | deal 0.61, ladder 0.80, good 40%, closer look 14.1%, n 778 | reverted: guardrail: trips sent for a closer look 14.1%, band 0.5% to 3.0% |
| 2026-12-04 | 7 | rolling_ladder.good 35 → 30 | 67.05 → 66.88 | 72.36 → 72.50 | deal 0.54, ladder 0.79, good 36%, closer look 10.7%, n 778 | reverted: not better by 1 |
| 2026-12-04 | 8 | price_curve.share_0 0.70 → 0.65 | 67.05 → 62.32 | 72.36 → 67.68 | deal 0.45, ladder 0.80, good 40%, closer look 7.6%, n 778 | reverted: not better by 1 |
| 2026-12-04 | 9 | weekend.candidate_threshold 70 → 72 | 67.05 → 66.84 | 72.36 → 72.36 | deal 0.54, ladder 0.80, good 40%, closer look 10.5%, n 778 | reverted: not better by 1 |
| 2026-12-04 | 10 | price_curve.share_2 1.00 → 1.05 | 67.05 → 67.05 | 72.36 → 72.36 | deal 0.54, ladder 0.80, good 40%, closer look 10.7%, n 778 | reverted: changes no decision up to its bound |
| 2026-12-04 | 11 | rolling_window_days 60 → 30 | 67.05 → 67.05 | 72.36 → 72.36 | deal 0.54, ladder 0.80, good 40%, closer look 10.7%, n 778 | reverted: changes no decision up to its bound |
| 2026-12-04 | 12 | rolling_ladder.typical 55 → 50 | 67.05 → 62.73 | 72.36 → 70.77 | deal 0.46, ladder 0.80, good 40%, closer look 7.6%, n 778 | reverted: not better by 1 |
| 2026-12-04 | 13 | dayoff.candidate_threshold 70 → 72 | 67.05 → 63.98 | 72.36 → 69.94 | deal 0.48, ladder 0.80, good 40%, closer look 8.2%, n 778 | reverted: not better by 1 |
| 2026-12-04 | night | 13 trials, 0 kept: no change | 67.05 → 67.05 | 72.36 → 72.36 | hindsight, 26 scan days 2026-11-09 to 2026-12-04 | |
| 2026-12-05 | 1 | price_curve.share_2 1.00 → 1.05 | 66.77 → 66.77 | 73.58 → 73.58 | deal 0.54, ladder 0.80, good 40%, closer look 10.3%, n 807 | reverted: changes no decision up to its bound |
| 2026-12-05 | 2 | dayoff.candidate_threshold 70 → 68 | 66.77 → 70.08 | 73.58 → 75.58 | deal 0.60, ladder 0.80, good 40%, closer look 13.8%, n 807 | reverted: guardrail: trips sent for a closer look 13.8%, band 0.5% to 3.0% |
| 2026-12-05 | 3 | rolling_ladder.typical 55 → 60 | 66.77 → 70.39 | 73.58 → 74.95 | deal 0.61, ladder 0.80, good 40%, closer look 14.2%, n 807 | reverted: guardrail: trips sent for a closer look 14.2%, band 0.5% to 3.0% |
| 2026-12-05 | 4 | weekend.candidate_threshold 70 → 72 | 66.77 → 66.56 | 73.58 → 73.58 | deal 0.53, ladder 0.80, good 40%, closer look 10.2%, n 807 | reverted: not better by 1 |
| 2026-12-05 | 5 | rolling_ladder.good 35 → 30 | 66.77 → 66.48 | 73.58 → 73.97 | deal 0.54, ladder 0.79, good 36%, closer look 10.3%, n 807 | reverted: not better by 1 |
| 2026-12-05 | 6 | price_curve.share_1 0.85 → 0.80 | 66.77 → 59.69 | 73.58 → 66.59 | deal 0.39, ladder 0.80, good 40%, closer look 5.7%, n 807 | reverted: not better by 1 |
| 2026-12-05 | 7 | price_curve.share_0 0.70 → 0.65 | 66.77 → 62.06 | 73.58 → 68.87 | deal 0.44, ladder 0.80, good 40%, closer look 7.3%, n 807 | reverted: not better by 1 |
| 2026-12-05 | 8 | rolling_window_days 60 → 90 | 66.77 → 66.77 | 73.58 → 73.58 | deal 0.54, ladder 0.80, good 40%, closer look 10.3%, n 807 | reverted: changes no decision up to its bound |
| 2026-12-05 | 9 | rolling_ladder.typical 55 → 50 | 66.77 → 62.46 | 73.58 → 71.99 | deal 0.45, ladder 0.80, good 40%, closer look 7.3%, n 807 | reverted: not better by 1 |
| 2026-12-05 | 10 | weekend.candidate_threshold 70 → 66 | 66.77 → 66.96 | 73.58 → 73.58 | deal 0.54, ladder 0.80, good 40%, closer look 10.4%, n 807 | reverted: guardrail: trips sent for a closer look 10.4%, band 0.5% to 3.0% |
| 2026-12-05 | 11 | dayoff.candidate_threshold 70 → 72 | 66.77 → 63.70 | 73.58 → 71.15 | deal 0.47, ladder 0.80, good 40%, closer look 7.9%, n 807 | reverted: not better by 1 |
| 2026-12-05 | 12 | price_curve.share_2 1.00 → 0.95 | 66.77 → 66.77 | 73.58 → 73.58 | deal 0.54, ladder 0.80, good 40%, closer look 10.3%, n 807 | reverted: changes no decision up to its bound |
| 2026-12-05 | 13 | rolling_window_days 60 → 30 | 66.77 → 66.77 | 73.58 → 73.58 | deal 0.54, ladder 0.80, good 40%, closer look 10.3%, n 807 | reverted: changes no decision up to its bound |
| 2026-12-05 | night | 13 trials, 0 kept: no change | 66.77 → 66.77 | 73.58 → 73.58 | hindsight, 27 scan days 2026-11-09 to 2026-12-05 | |
| 2026-12-06 | 1 | dayoff.candidate_threshold 70 → 68 | 66.77 → 70.08 | 73.11 → 75.08 | deal 0.60, ladder 0.80, good 40%, closer look 13.8%, n 807 | reverted: guardrail: trips sent for a closer look 13.8%, band 0.5% to 3.0% |
| 2026-12-06 | 2 | price_curve.share_2 1.00 → 1.05 | 66.77 → 66.77 | 73.11 → 73.11 | deal 0.54, ladder 0.80, good 40%, closer look 10.3%, n 807 | reverted: changes no decision up to its bound |
| 2026-12-06 | 3 | rolling_window_days 60 → 30 | 66.77 → 66.77 | 73.11 → 73.11 | deal 0.54, ladder 0.80, good 40%, closer look 10.3%, n 807 | reverted: changes no decision up to its bound |
| 2026-12-06 | 4 | rolling_ladder.good 35 → 30 | 66.77 → 66.48 | 73.11 → 73.58 | deal 0.54, ladder 0.79, good 36%, closer look 10.3%, n 807 | reverted: not better by 1 |
| 2026-12-06 | 5 | rolling_ladder.typical 55 → 50 | 66.77 → 62.46 | 73.11 → 71.56 | deal 0.45, ladder 0.80, good 40%, closer look 7.3%, n 807 | reverted: not better by 1 |
| 2026-12-06 | 6 | price_curve.share_0 0.70 → 0.65 | 66.77 → 62.06 | 73.11 → 68.53 | deal 0.44, ladder 0.80, good 40%, closer look 7.3%, n 807 | reverted: not better by 1 |
| 2026-12-06 | 7 | price_curve.share_1 0.85 → 0.80 | 66.77 → 59.69 | 73.11 → 66.33 | deal 0.39, ladder 0.80, good 40%, closer look 5.7%, n 807 | reverted: not better by 1 |
| 2026-12-06 | 8 | weekend.candidate_threshold 70 → 66 | 66.77 → 66.96 | 73.11 → 73.11 | deal 0.54, ladder 0.80, good 40%, closer look 10.4%, n 807 | reverted: guardrail: trips sent for a closer look 10.4%, band 0.5% to 3.0% |
| 2026-12-06 | 9 | rolling_window_days 60 → 90 | 66.77 → 66.77 | 73.11 → 73.11 | deal 0.54, ladder 0.80, good 40%, closer look 10.3%, n 807 | reverted: changes no decision up to its bound |
| 2026-12-06 | 10 | rolling_ladder.typical 55 → 60 | 66.77 → 70.39 | 73.11 → 74.47 | deal 0.61, ladder 0.80, good 40%, closer look 14.2%, n 807 | reverted: guardrail: trips sent for a closer look 14.2%, band 0.5% to 3.0% |
| 2026-12-06 | 11 | price_curve.share_2 1.00 → 0.95 | 66.77 → 66.77 | 73.11 → 73.11 | deal 0.54, ladder 0.80, good 40%, closer look 10.3%, n 807 | reverted: changes no decision up to its bound |
| 2026-12-06 | 12 | dayoff.candidate_threshold 70 → 72 | 66.77 → 63.70 | 73.11 → 70.75 | deal 0.47, ladder 0.80, good 40%, closer look 7.9%, n 807 | reverted: not better by 1 |
| 2026-12-06 | 13 | weekend.candidate_threshold 70 → 72 | 66.77 → 66.56 | 73.11 → 73.11 | deal 0.53, ladder 0.80, good 40%, closer look 10.2%, n 807 | reverted: not better by 1 |
| 2026-12-06 | night | 13 trials, 0 kept: no change | 66.77 → 66.77 | 73.11 → 73.11 | hindsight, 28 scan days 2026-11-09 to 2026-12-06 | |
| 2026-12-07 | 1 | dayoff.candidate_threshold 70 → 72 | 68.25 → 65.05 | 72.08 → 69.53 | deal 0.49, ladder 0.81, good 41%, closer look 8.8%, n 769 | reverted: not better by 1 |
| 2026-12-07 | 2 | weekend.candidate_threshold 70 → 66 | 68.25 → 68.44 | 72.08 → 72.08 | deal 0.56, ladder 0.81, good 41%, closer look 11.2%, n 769 | reverted: guardrail: trips sent for a closer look 11.2%, band 0.5% to 3.0% |
| 2026-12-07 | 3 | rolling_window_days 60 → 90 | 68.25 → 68.25 | 72.08 → 72.08 | deal 0.56, ladder 0.81, good 41%, closer look 11.1%, n 769 | reverted: changes no decision up to its bound |
| 2026-12-07 | 4 | rolling_ladder.typical 55 → 50 | 68.25 → 63.87 | 72.08 → 70.41 | deal 0.47, ladder 0.81, good 41%, closer look 8.2%, n 769 | reverted: not better by 1 |
| 2026-12-07 | 5 | price_curve.share_1 0.85 → 0.80 | 68.25 → 60.98 | 72.08 → 65.28 | deal 0.41, ladder 0.81, good 41%, closer look 6.4%, n 769 | reverted: not better by 1 |
| 2026-12-07 | 6 | price_curve.share_0 0.70 → 0.65 | 68.25 → 63.62 | 72.08 → 67.12 | deal 0.47, ladder 0.81, good 41%, closer look 8.1%, n 769 | reverted: not better by 1 |
| 2026-12-07 | 7 | price_curve.share_2 1.00 → 0.95 | 68.25 → 68.25 | 72.08 → 72.08 | deal 0.56, ladder 0.81, good 41%, closer look 11.1%, n 769 | reverted: changes no decision up to its bound |
| 2026-12-07 | 8 | rolling_ladder.good 35 → 30 | 68.25 → 68.11 | 72.08 → 73.13 | deal 0.56, ladder 0.80, good 38%, closer look 11.1%, n 769 | reverted: not better by 1 |
| 2026-12-07 | 9 | price_curve.share_2 1.00 → 1.05 | 68.25 → 68.25 | 72.08 → 72.08 | deal 0.56, ladder 0.81, good 41%, closer look 11.1%, n 769 | reverted: changes no decision up to its bound |
| 2026-12-07 | 10 | rolling_window_days 60 → 30 | 68.25 → 68.25 | 72.08 → 72.08 | deal 0.56, ladder 0.81, good 41%, closer look 11.1%, n 769 | reverted: changes no decision up to its bound |
| 2026-12-07 | 11 | dayoff.candidate_threshold 70 → 68 | 68.25 → 71.53 | 72.08 → 74.53 | deal 0.62, ladder 0.81, good 41%, closer look 14.6%, n 769 | reverted: guardrail: trips sent for a closer look 14.6%, band 0.5% to 3.0% |
| 2026-12-07 | 12 | weekend.candidate_threshold 70 → 72 | 68.25 → 68.05 | 72.08 → 72.08 | deal 0.55, ladder 0.81, good 41%, closer look 10.9%, n 769 | reverted: not better by 1 |
| 2026-12-07 | 13 | rolling_ladder.typical 55 → 60 | 68.25 → 71.83 | 72.08 → 73.88 | deal 0.63, ladder 0.81, good 41%, closer look 15.1%, n 769 | reverted: guardrail: trips sent for a closer look 15.1%, band 0.5% to 3.0% |
| 2026-12-07 | night | 13 trials, 0 kept: no change | 68.25 → 68.25 | 72.08 → 72.08 | hindsight, 29 scan days 2026-11-09 to 2026-12-07 | |
| 2026-12-08 | 1 | weekend.candidate_threshold 70 → 66 | 69.84 → 70.00 | 67.07 → 67.07 | deal 0.60, ladder 0.80, good 43%, closer look 12.4%, n 873 | reverted: guardrail: trips sent for a closer look 12.4%, band 0.5% to 3.0% |
| 2026-12-08 | 2 | dayoff.candidate_threshold 70 → 72 | 69.84 → 67.12 | 67.07 → 62.99 | deal 0.54, ladder 0.80, good 43%, closer look 10.0%, n 873 | reverted: not better by 1 |
| 2026-12-08 | 3 | price_curve.share_0 0.70 → 0.65 | 69.84 → 65.59 | 67.07 → 59.60 | deal 0.51, ladder 0.80, good 43%, closer look 9.0%, n 873 | reverted: not better by 1 |
| 2026-12-08 | 4 | price_curve.share_2 1.00 → 0.95 | 69.84 → 69.84 | 67.07 → 67.07 | deal 0.59, ladder 0.80, good 43%, closer look 12.3%, n 873 | reverted: changes no decision up to its bound |
| 2026-12-08 | 5 | rolling_ladder.typical 55 → 60 | 69.84 → 72.32 | 67.07 → 70.22 | deal 0.64, ladder 0.80, good 43%, closer look 16.2%, n 873 | reverted: guardrail: trips sent for a closer look 16.2%, band 0.5% to 3.0% |
| 2026-12-08 | 6 | rolling_window_days 60 → 90 | 69.84 → 69.84 | 67.07 → 67.07 | deal 0.59, ladder 0.80, good 43%, closer look 12.3%, n 873 | reverted: changes no decision up to its bound |
| 2026-12-08 | 7 | rolling_ladder.good 35 → 30 | 69.84 → 69.72 | 67.07 → 67.14 | deal 0.59, ladder 0.80, good 40%, closer look 12.3%, n 873 | reverted: not better by 1 |
| 2026-12-08 | 8 | price_curve.share_1 0.85 → 0.80 | 69.84 → 62.62 | 67.07 → 59.93 | deal 0.45, ladder 0.80, good 43%, closer look 7.1%, n 873 | reverted: not better by 1 |
| 2026-12-08 | 9 | dayoff.candidate_threshold 70 → 68 | 69.84 → 72.21 | 67.07 → 71.02 | deal 0.64, ladder 0.80, good 43%, closer look 15.8%, n 873 | reverted: guardrail: trips sent for a closer look 15.8%, band 0.5% to 3.0% |
| 2026-12-08 | 10 | price_curve.share_2 1.00 → 1.05 | 69.84 → 69.84 | 67.07 → 67.07 | deal 0.59, ladder 0.80, good 43%, closer look 12.3%, n 873 | reverted: changes no decision up to its bound |
| 2026-12-08 | 11 | weekend.candidate_threshold 70 → 72 | 69.84 → 69.69 | 67.07 → 67.07 | deal 0.59, ladder 0.80, good 43%, closer look 12.1%, n 873 | reverted: not better by 1 |
| 2026-12-08 | 12 | rolling_ladder.typical 55 → 50 | 69.84 → 66.38 | 67.07 → 63.61 | deal 0.52, ladder 0.80, good 43%, closer look 9.5%, n 873 | reverted: not better by 1 |
| 2026-12-08 | 13 | rolling_window_days 60 → 30 | 69.84 → 69.84 | 67.07 → 67.07 | deal 0.59, ladder 0.80, good 43%, closer look 12.3%, n 873 | reverted: changes no decision up to its bound |
| 2026-12-08 | night | 13 trials, 0 kept: no change | 69.84 → 69.84 | 67.07 → 67.07 | hindsight, 30 scan days 2026-11-09 to 2026-12-08 | |
| 2026-12-09 | 1 | weekend.candidate_threshold 70 → 72 | 69.94 → 69.78 | 68.66 → 68.66 | deal 0.58, ladder 0.81, good 44%, closer look 11.9%, n 901 | reverted: not better by 1 |
| 2026-12-09 | 2 | rolling_ladder.good 35 → 30 | 69.94 → 69.61 | 68.66 → 69.22 | deal 0.58, ladder 0.81, good 41%, closer look 12.0%, n 901 | reverted: not better by 1 |
| 2026-12-09 | 3 | dayoff.candidate_threshold 70 → 72 | 69.94 → 67.23 | 68.66 → 64.81 | deal 0.53, ladder 0.81, good 44%, closer look 9.8%, n 901 | reverted: not better by 1 |
| 2026-12-09 | 4 | price_curve.share_2 1.00 → 1.05 | 69.94 → 69.94 | 68.66 → 68.66 | deal 0.58, ladder 0.81, good 44%, closer look 12.0%, n 901 | reverted: changes no decision up to its bound |
| 2026-12-09 | 5 | rolling_window_days 60 → 90 | 69.94 → 69.94 | 68.66 → 68.66 | deal 0.58, ladder 0.81, good 44%, closer look 12.0%, n 901 | reverted: changes no decision up to its bound |
| 2026-12-09 | 6 | price_curve.share_1 0.85 → 0.80 | 69.94 → 63.04 | 68.66 → 61.18 | deal 0.45, ladder 0.81, good 44%, closer look 7.1%, n 901 | reverted: not better by 1 |
| 2026-12-09 | 7 | rolling_ladder.typical 55 → 50 | 69.94 → 66.87 | 68.66 → 65.41 | deal 0.52, ladder 0.81, good 44%, closer look 9.5%, n 901 | reverted: not better by 1 |
| 2026-12-09 | 8 | price_curve.share_0 0.70 → 0.65 | 69.94 → 65.54 | 68.66 → 62.21 | deal 0.50, ladder 0.81, good 44%, closer look 8.8%, n 901 | reverted: not better by 1 |
| 2026-12-09 | 9 | weekend.candidate_threshold 70 → 66 | 69.94 → 70.08 | 68.66 → 68.66 | deal 0.59, ladder 0.81, good 44%, closer look 12.1%, n 901 | reverted: guardrail: trips sent for a closer look 12.1%, band 0.5% to 3.0% |
| 2026-12-09 | 10 | dayoff.candidate_threshold 70 → 68 | 69.94 → 72.79 | 68.66 → 72.05 | deal 0.64, ladder 0.81, good 44%, closer look 15.7%, n 901 | reverted: guardrail: trips sent for a closer look 15.7%, band 0.5% to 3.0% |
| 2026-12-09 | 11 | rolling_ladder.typical 55 → 60 | 69.94 → 72.42 | 68.66 → 71.66 | deal 0.63, ladder 0.81, good 44%, closer look 15.5%, n 901 | reverted: guardrail: trips sent for a closer look 15.5%, band 0.5% to 3.0% |
| 2026-12-09 | 12 | price_curve.share_2 1.00 → 0.95 | 69.94 → 69.94 | 68.66 → 68.66 | deal 0.58, ladder 0.81, good 44%, closer look 12.0%, n 901 | reverted: changes no decision up to its bound |
| 2026-12-09 | 13 | rolling_window_days 60 → 30 | 69.94 → 69.94 | 68.66 → 68.66 | deal 0.58, ladder 0.81, good 44%, closer look 12.0%, n 901 | reverted: changes no decision up to its bound |
| 2026-12-09 | night | 13 trials, 0 kept: no change | 69.94 → 69.94 | 68.66 → 68.66 | hindsight, 31 scan days 2026-11-09 to 2026-12-09 | |
| 2026-12-10 | 1 | rolling_ladder.good 35 → 30 | 68.42 → 68.41 | 68.92 → 67.84 | deal 0.57, ladder 0.80, good 40%, closer look 12.0%, n 1014 | reverted: not better by 1 |
| 2026-12-10 | 2 | price_curve.share_0 0.70 → 0.65 | 68.42 → 64.25 | 68.92 → 63.73 | deal 0.49, ladder 0.80, good 44%, closer look 8.6%, n 1014 | reverted: not better by 1 |
| 2026-12-10 | 3 | rolling_ladder.typical 55 → 60 | 68.42 → 70.98 | 68.92 → 70.95 | deal 0.62, ladder 0.80, good 44%, closer look 15.6%, n 1014 | reverted: guardrail: trips sent for a closer look 15.6%, band 0.5% to 3.0% |
| 2026-12-10 | 4 | weekend.candidate_threshold 70 → 66 | 68.42 → 68.56 | 68.92 → 68.92 | deal 0.58, ladder 0.80, good 44%, closer look 12.1%, n 1014 | reverted: guardrail: trips sent for a closer look 12.1%, band 0.5% to 3.0% |
| 2026-12-10 | 5 | price_curve.share_2 1.00 → 1.05 | 68.42 → 68.42 | 68.92 → 68.92 | deal 0.57, ladder 0.80, good 44%, closer look 12.0%, n 1014 | reverted: changes no decision up to its bound |
| 2026-12-10 | 6 | rolling_window_days 60 → 30 | 68.42 → 68.42 | 68.92 → 69.03 | deal 0.57, ladder 0.80, good 44%, closer look 12.0%, n 1014 | reverted: changes no decision up to its bound |
| 2026-12-10 | 7 | dayoff.candidate_threshold 70 → 68 | 68.42 → 71.20 | 68.92 → 72.36 | deal 0.63, ladder 0.80, good 44%, closer look 15.6%, n 1014 | reverted: guardrail: trips sent for a closer look 15.6%, band 0.5% to 3.0% |
| 2026-12-10 | 8 | price_curve.share_1 0.85 → 0.80 | 68.42 → 62.40 | 68.92 → 62.89 | deal 0.45, ladder 0.80, good 44%, closer look 7.0%, n 1014 | reverted: not better by 1 |
| 2026-12-10 | 9 | rolling_ladder.typical 55 → 50 | 68.42 → 66.10 | 68.92 → 66.49 | deal 0.53, ladder 0.80, good 44%, closer look 9.5%, n 1014 | reverted: not better by 1 |
| 2026-12-10 | 10 | rolling_window_days 60 → 90 | 68.42 → 68.42 | 68.92 → 68.92 | deal 0.57, ladder 0.80, good 44%, closer look 12.0%, n 1014 | reverted: changes no decision up to its bound |
| 2026-12-10 | 11 | dayoff.candidate_threshold 70 → 72 | 68.42 → 66.15 | 68.92 → 64.89 | deal 0.53, ladder 0.80, good 44%, closer look 9.7%, n 1014 | reverted: not better by 1 |
| 2026-12-10 | 12 | price_curve.share_2 1.00 → 0.95 | 68.42 → 68.42 | 68.92 → 68.92 | deal 0.57, ladder 0.80, good 44%, closer look 12.0%, n 1014 | reverted: changes no decision up to its bound |
| 2026-12-10 | 13 | weekend.candidate_threshold 70 → 72 | 68.42 → 68.28 | 68.92 → 68.92 | deal 0.57, ladder 0.80, good 44%, closer look 11.9%, n 1014 | reverted: not better by 1 |
| 2026-12-10 | night | 13 trials, 0 kept: no change | 68.42 → 68.42 | 68.92 → 68.92 | hindsight, 32 scan days 2026-11-09 to 2026-12-10 | |
| 2026-12-11 | 1 | rolling_ladder.typical 55 → 50 | 69.44 → 67.38 | 70.64 → 68.27 | deal 0.53, ladder 0.82, good 46%, closer look 10.3%, n 902 | reverted: not better by 1 |
| 2026-12-11 | 2 | rolling_window_days 60 → 90 | 69.44 → 69.44 | 70.64 → 70.64 | deal 0.57, ladder 0.82, good 46%, closer look 12.8%, n 902 | reverted: changes no decision up to its bound |
| 2026-12-11 | 3 | weekend.candidate_threshold 70 → 72 | 69.44 → 69.30 | 70.64 → 70.64 | deal 0.57, ladder 0.82, good 46%, closer look 12.6%, n 902 | reverted: not better by 1 |
| 2026-12-11 | 4 | dayoff.candidate_threshold 70 → 68 | 69.44 → 72.48 | 70.64 → 75.16 | deal 0.63, ladder 0.82, good 46%, closer look 16.2%, n 902 | reverted: guardrail: trips sent for a closer look 16.2%, band 0.5% to 3.0% |
| 2026-12-11 | 5 | price_curve.share_0 0.70 → 0.65 | 69.44 → 65.45 | 70.64 → 66.06 | deal 0.49, ladder 0.82, good 46%, closer look 9.3%, n 902 | reverted: not better by 1 |
| 2026-12-11 | 6 | price_curve.share_1 0.85 → 0.80 | 69.44 → 63.52 | 70.64 → 65.11 | deal 0.46, ladder 0.82, good 46%, closer look 7.5%, n 902 | reverted: not better by 1 |
| 2026-12-11 | 7 | price_curve.share_2 1.00 → 1.05 | 69.44 → 69.44 | 70.64 → 70.64 | deal 0.57, ladder 0.82, good 46%, closer look 12.8%, n 902 | reverted: changes no decision up to its bound |
| 2026-12-11 | 8 | rolling_ladder.good 35 → 30 | 69.44 → 69.34 | 70.64 → 69.47 | deal 0.57, ladder 0.81, good 42%, closer look 12.8%, n 902 | reverted: not better by 1 |
| 2026-12-11 | 9 | rolling_window_days 60 → 30 | 69.44 → 69.44 | 70.64 → 71.32 | deal 0.57, ladder 0.82, good 46%, closer look 12.8%, n 902 | reverted: changes no decision up to its bound |
| 2026-12-11 | 10 | price_curve.share_2 1.00 → 0.95 | 69.44 → 69.44 | 70.64 → 70.64 | deal 0.57, ladder 0.82, good 46%, closer look 12.8%, n 902 | reverted: changes no decision up to its bound |
| 2026-12-11 | 11 | weekend.candidate_threshold 70 → 66 | 69.44 → 69.59 | 70.64 → 70.99 | deal 0.58, ladder 0.82, good 46%, closer look 12.9%, n 902 | reverted: guardrail: trips sent for a closer look 12.9%, band 0.5% to 3.0% |
| 2026-12-11 | 12 | dayoff.candidate_threshold 70 → 72 | 69.44 → 67.42 | 70.64 → 66.98 | deal 0.53, ladder 0.82, good 46%, closer look 10.5%, n 902 | reverted: not better by 1 |
| 2026-12-11 | 13 | rolling_ladder.typical 55 → 60 | 69.44 → 72.25 | 70.64 → 74.12 | deal 0.63, ladder 0.82, good 46%, closer look 16.2%, n 902 | reverted: guardrail: trips sent for a closer look 16.2%, band 0.5% to 3.0% |
| 2026-12-11 | night | 13 trials, 0 kept: no change | 69.44 → 69.44 | 70.64 → 70.64 | hindsight, 33 scan days 2026-11-09 to 2026-12-11 | |
| 2026-12-12 | 1 | rolling_ladder.typical 55 → 60 | 69.23 → 72.04 | 72.33 → 75.35 | deal 0.63, ladder 0.81, good 45%, closer look 15.8%, n 921 | reverted: guardrail: trips sent for a closer look 15.8%, band 0.5% to 3.0% |
| 2026-12-12 | 2 | price_curve.share_0 0.70 → 0.65 | 69.23 → 65.23 | 72.33 → 67.97 | deal 0.49, ladder 0.81, good 45%, closer look 9.1%, n 921 | reverted: not better by 1 |
| 2026-12-12 | 3 | rolling_window_days 60 → 90 | 69.23 → 69.23 | 72.33 → 72.33 | deal 0.57, ladder 0.81, good 45%, closer look 12.5%, n 921 | reverted: changes no decision up to its bound |
| 2026-12-12 | 4 | price_curve.share_2 1.00 → 0.95 | 69.23 → 69.23 | 72.33 → 72.33 | deal 0.57, ladder 0.81, good 45%, closer look 12.5%, n 921 | reverted: changes no decision up to its bound |
| 2026-12-12 | 5 | rolling_ladder.good 35 → 30 | 69.23 → 69.12 | 72.33 → 71.47 | deal 0.57, ladder 0.81, good 42%, closer look 12.5%, n 921 | reverted: not better by 1 |
| 2026-12-12 | 6 | dayoff.candidate_threshold 70 → 72 | 69.23 → 67.20 | 72.33 → 69.08 | deal 0.53, ladder 0.81, good 45%, closer look 10.3%, n 921 | reverted: not better by 1 |
| 2026-12-12 | 7 | price_curve.share_1 0.85 → 0.80 | 69.23 → 63.30 | 72.33 → 66.66 | deal 0.45, ladder 0.81, good 45%, closer look 7.4%, n 921 | reverted: not better by 1 |
| 2026-12-12 | 8 | weekend.candidate_threshold 70 → 66 | 69.23 → 69.37 | 72.33 → 72.90 | deal 0.57, ladder 0.81, good 45%, closer look 12.6%, n 921 | reverted: guardrail: trips sent for a closer look 12.6%, band 0.5% to 3.0% |
| 2026-12-12 | 9 | price_curve.share_2 1.00 → 1.05 | 69.23 → 69.23 | 72.33 → 72.33 | deal 0.57, ladder 0.81, good 45%, closer look 12.5%, n 921 | reverted: changes no decision up to its bound |
| 2026-12-12 | 10 | dayoff.candidate_threshold 70 → 68 | 69.23 → 72.28 | 72.33 → 75.73 | deal 0.63, ladder 0.81, good 45%, closer look 15.8%, n 921 | reverted: guardrail: trips sent for a closer look 15.8%, band 0.5% to 3.0% |
| 2026-12-12 | 11 | rolling_ladder.typical 55 → 50 | 69.23 → 67.16 | 72.33 → 70.12 | deal 0.53, ladder 0.81, good 45%, closer look 10.1%, n 921 | reverted: not better by 1 |
| 2026-12-12 | 12 | rolling_window_days 60 → 30 | 69.23 → 69.23 | 72.33 → 72.89 | deal 0.57, ladder 0.81, good 45%, closer look 12.5%, n 921 | reverted: changes no decision up to its bound |
| 2026-12-12 | 13 | weekend.candidate_threshold 70 → 72 | 69.23 → 69.08 | 72.33 → 72.33 | deal 0.57, ladder 0.81, good 45%, closer look 12.4%, n 921 | reverted: not better by 1 |
| 2026-12-12 | night | 13 trials, 0 kept: no change | 69.23 → 69.23 | 72.33 → 72.33 | hindsight, 34 scan days 2026-11-09 to 2026-12-12 | |
| 2026-12-13 | 1 | rolling_window_days 60 → 30 | 69.95 → 69.95 | 71.10 → 71.19 | deal 0.58, ladder 0.82, good 47%, closer look 13.3%, n 890 | reverted: changes no decision up to its bound |
| 2026-12-13 | 2 | price_curve.share_1 0.85 → 0.80 | 69.95 → 64.23 | 71.10 → 65.61 | deal 0.47, ladder 0.82, good 47%, closer look 8.0%, n 890 | reverted: not better by 1 |
| 2026-12-13 | 3 | price_curve.share_0 0.70 → 0.65 | 69.95 → 66.08 | 71.10 → 66.80 | deal 0.50, ladder 0.82, good 47%, closer look 9.8%, n 890 | reverted: not better by 1 |
| 2026-12-13 | 4 | rolling_ladder.typical 55 → 50 | 69.95 → 67.96 | 71.10 → 69.37 | deal 0.54, ladder 0.82, good 47%, closer look 10.8%, n 890 | reverted: not better by 1 |
| 2026-12-13 | 5 | rolling_ladder.good 35 → 30 | 69.95 → 69.91 | 71.10 → 69.75 | deal 0.58, ladder 0.82, good 43%, closer look 13.3%, n 890 | reverted: not better by 1 |
| 2026-12-13 | 6 | price_curve.share_2 1.00 → 1.05 | 69.95 → 69.95 | 71.10 → 71.10 | deal 0.58, ladder 0.82, good 47%, closer look 13.3%, n 890 | reverted: changes no decision up to its bound |
| 2026-12-13 | 7 | weekend.candidate_threshold 70 → 72 | 69.95 → 69.81 | 71.10 → 71.10 | deal 0.58, ladder 0.82, good 47%, closer look 13.2%, n 890 | reverted: not better by 1 |
| 2026-12-13 | 8 | dayoff.candidate_threshold 70 → 72 | 69.95 → 68.00 | 71.10 → 68.13 | deal 0.54, ladder 0.82, good 47%, closer look 11.0%, n 890 | reverted: not better by 1 |
| 2026-12-13 | 9 | dayoff.candidate_threshold 70 → 68 | 69.95 → 73.04 | 71.10 → 74.24 | deal 0.64, ladder 0.82, good 47%, closer look 16.6%, n 890 | reverted: guardrail: trips sent for a closer look 16.6%, band 0.5% to 3.0% |
| 2026-12-13 | 10 | weekend.candidate_threshold 70 → 66 | 69.95 → 70.09 | 71.10 → 71.61 | deal 0.58, ladder 0.82, good 47%, closer look 13.4%, n 890 | reverted: guardrail: trips sent for a closer look 13.4%, band 0.5% to 3.0% |
| 2026-12-13 | 11 | rolling_window_days 60 → 90 | 69.95 → 69.95 | 71.10 → 71.10 | deal 0.58, ladder 0.82, good 47%, closer look 13.3%, n 890 | reverted: changes no decision up to its bound |
| 2026-12-13 | 12 | price_curve.share_2 1.00 → 0.95 | 69.95 → 69.95 | 71.10 → 71.10 | deal 0.58, ladder 0.82, good 47%, closer look 13.3%, n 890 | reverted: changes no decision up to its bound |
| 2026-12-13 | 13 | rolling_ladder.typical 55 → 60 | 69.95 → 72.80 | 71.10 → 73.66 | deal 0.64, ladder 0.82, good 47%, closer look 16.6%, n 890 | reverted: guardrail: trips sent for a closer look 16.6%, band 0.5% to 3.0% |
| 2026-12-13 | night | 13 trials, 0 kept: no change | 69.95 → 69.95 | 71.10 → 71.10 | hindsight, 35 scan days 2026-11-09 to 2026-12-13 | |
| 2026-12-14 | 1 | rolling_window_days 60 → 90 | 69.58 → 69.58 | 70.33 → 70.33 | deal 0.58, ladder 0.81, good 45%, closer look 12.8%, n 927 | reverted: changes no decision up to its bound |
| 2026-12-14 | 2 | price_curve.share_2 1.00 → 0.95 | 69.58 → 69.58 | 70.33 → 70.33 | deal 0.58, ladder 0.81, good 45%, closer look 12.8%, n 927 | reverted: changes no decision up to its bound |
| 2026-12-14 | 3 | rolling_ladder.typical 55 → 60 | 69.58 → 72.41 | 70.33 → 72.56 | deal 0.63, ladder 0.81, good 45%, closer look 16.1%, n 927 | reverted: guardrail: trips sent for a closer look 16.1%, band 0.5% to 3.0% |
| 2026-12-14 | 4 | price_curve.share_0 0.70 → 0.65 | 69.58 → 65.76 | 70.33 → 65.86 | deal 0.50, ladder 0.81, good 45%, closer look 9.5%, n 927 | reverted: not better by 1 |
| 2026-12-14 | 5 | dayoff.candidate_threshold 70 → 68 | 69.58 → 72.65 | 70.33 → 72.89 | deal 0.64, ladder 0.81, good 45%, closer look 16.1%, n 927 | reverted: guardrail: trips sent for a closer look 16.1%, band 0.5% to 3.0% |
| 2026-12-14 | 6 | rolling_ladder.good 35 → 30 | 69.58 → 69.81 | 70.33 → 68.78 | deal 0.58, ladder 0.82, good 42%, closer look 12.8%, n 927 | reverted: not better by 1 |
| 2026-12-14 | 7 | weekend.candidate_threshold 70 → 72 | 69.58 → 69.45 | 70.33 → 70.33 | deal 0.57, ladder 0.81, good 45%, closer look 12.7%, n 927 | reverted: not better by 1 |
| 2026-12-14 | 8 | price_curve.share_1 0.85 → 0.80 | 69.58 → 63.93 | 70.33 → 65.37 | deal 0.46, ladder 0.81, good 45%, closer look 7.8%, n 927 | reverted: not better by 1 |
| 2026-12-14 | 9 | weekend.candidate_threshold 70 → 66 | 69.58 → 69.72 | 70.33 → 70.77 | deal 0.58, ladder 0.81, good 45%, closer look 12.9%, n 927 | reverted: guardrail: trips sent for a closer look 12.9%, band 0.5% to 3.0% |
| 2026-12-14 | 10 | rolling_ladder.typical 55 → 50 | 69.58 → 67.61 | 70.33 → 68.09 | deal 0.54, ladder 0.81, good 45%, closer look 10.5%, n 927 | reverted: not better by 1 |
| 2026-12-14 | 11 | dayoff.candidate_threshold 70 → 72 | 69.58 → 67.65 | 70.33 → 67.28 | deal 0.54, ladder 0.81, good 45%, closer look 10.7%, n 927 | reverted: not better by 1 |
| 2026-12-14 | 12 | rolling_window_days 60 → 30 | 69.58 → 69.58 | 70.33 → 70.64 | deal 0.58, ladder 0.81, good 45%, closer look 12.8%, n 927 | reverted: changes no decision up to its bound |
| 2026-12-14 | 13 | price_curve.share_2 1.00 → 1.05 | 69.58 → 69.58 | 70.33 → 70.33 | deal 0.58, ladder 0.81, good 45%, closer look 12.8%, n 927 | reverted: changes no decision up to its bound |
| 2026-12-14 | night | 13 trials, 0 kept: no change | 69.58 → 69.58 | 70.33 → 70.33 | hindsight, 36 scan days 2026-11-09 to 2026-12-14 | |
| 2026-12-15 | 1 | price_curve.share_0 0.70 → 0.65 | 69.56 → 65.42 | 71.52 → 67.66 | deal 0.50, ladder 0.81, good 43%, closer look 9.0%, n 1047 | reverted: not better by 1 |
| 2026-12-15 | 2 | dayoff.candidate_threshold 70 → 72 | 69.56 → 67.49 | 71.52 → 68.66 | deal 0.54, ladder 0.81, good 43%, closer look 10.2%, n 1047 | reverted: not better by 1 |
| 2026-12-15 | 3 | price_curve.share_1 0.85 → 0.80 | 69.56 → 63.73 | 71.52 → 66.53 | deal 0.47, ladder 0.81, good 43%, closer look 7.4%, n 1047 | reverted: not better by 1 |
| 2026-12-15 | 4 | rolling_window_days 60 → 30 | 69.56 → 69.56 | 71.52 → 71.81 | deal 0.58, ladder 0.81, good 43%, closer look 12.5%, n 1047 | reverted: changes no decision up to its bound |
| 2026-12-15 | 5 | rolling_ladder.typical 55 → 60 | 69.56 → 72.25 | 71.52 → 73.45 | deal 0.64, ladder 0.81, good 43%, closer look 15.7%, n 1047 | reverted: guardrail: trips sent for a closer look 15.7%, band 0.5% to 3.0% |
| 2026-12-15 | 6 | rolling_ladder.good 35 → 30 | 69.56 → 69.61 | 71.52 → 70.58 | deal 0.58, ladder 0.81, good 40%, closer look 12.4%, n 1047 | reverted: not better by 1 |
| 2026-12-15 | 7 | price_curve.share_2 1.00 → 1.05 | 69.56 → 69.56 | 71.52 → 71.52 | deal 0.58, ladder 0.81, good 43%, closer look 12.5%, n 1047 | reverted: changes no decision up to its bound |
| 2026-12-15 | 8 | weekend.candidate_threshold 70 → 72 | 69.56 → 69.43 | 71.52 → 71.52 | deal 0.58, ladder 0.81, good 43%, closer look 12.4%, n 1047 | reverted: not better by 1 |
| 2026-12-15 | 9 | rolling_ladder.typical 55 → 50 | 69.56 → 67.45 | 71.52 → 69.83 | deal 0.54, ladder 0.81, good 43%, closer look 10.0%, n 1047 | reverted: not better by 1 |
| 2026-12-15 | 10 | price_curve.share_2 1.00 → 0.95 | 69.56 → 69.56 | 71.52 → 71.52 | deal 0.58, ladder 0.81, good 43%, closer look 12.5%, n 1047 | reverted: changes no decision up to its bound |
| 2026-12-15 | 11 | rolling_window_days 60 → 90 | 69.56 → 69.56 | 71.52 → 71.52 | deal 0.58, ladder 0.81, good 43%, closer look 12.5%, n 1047 | reverted: changes no decision up to its bound |
| 2026-12-15 | 12 | weekend.candidate_threshold 70 → 66 | 69.56 → 69.69 | 71.52 → 72.10 | deal 0.59, ladder 0.81, good 43%, closer look 12.6%, n 1047 | reverted: guardrail: trips sent for a closer look 12.6%, band 0.5% to 3.0% |
| 2026-12-15 | 13 | dayoff.candidate_threshold 70 → 68 | 69.56 → 72.36 | 71.52 → 73.54 | deal 0.64, ladder 0.81, good 43%, closer look 15.8%, n 1047 | reverted: guardrail: trips sent for a closer look 15.8%, band 0.5% to 3.0% |
| 2026-12-15 | night | 13 trials, 0 kept: no change | 69.56 → 69.56 | 71.52 → 71.52 | hindsight, 37 scan days 2026-11-09 to 2026-12-15 | |
| 2026-12-16 | 1 | price_curve.share_1 0.85 → 0.80 | 69.14 → 63.23 | 69.25 → 64.56 | deal 0.47, ladder 0.80, good 42%, closer look 7.3%, n 1116 | reverted: not better by 1 |
| 2026-12-16 | 2 | weekend.candidate_threshold 70 → 66 | 69.14 → 69.27 | 69.25 → 70.04 | deal 0.59, ladder 0.80, good 42%, closer look 12.3%, n 1116 | reverted: guardrail: trips sent for a closer look 12.3%, band 0.5% to 3.0% |
| 2026-12-16 | 3 | price_curve.share_2 1.00 → 0.95 | 69.14 → 69.14 | 69.25 → 69.25 | deal 0.58, ladder 0.80, good 42%, closer look 12.2%, n 1116 | reverted: changes no decision up to its bound |
| 2026-12-16 | 4 | dayoff.candidate_threshold 70 → 68 | 69.14 → 72.05 | 69.25 → 71.42 | deal 0.64, ladder 0.80, good 42%, closer look 15.4%, n 1116 | reverted: guardrail: trips sent for a closer look 15.4%, band 0.5% to 3.0% |
| 2026-12-16 | 5 | rolling_window_days 60 → 90 | 69.14 → 69.14 | 69.25 → 69.25 | deal 0.58, ladder 0.80, good 42%, closer look 12.2%, n 1116 | reverted: changes no decision up to its bound |
| 2026-12-16 | 6 | rolling_ladder.typical 55 → 60 | 69.14 → 71.84 | 69.25 → 71.28 | deal 0.64, ladder 0.80, good 42%, closer look 15.2%, n 1116 | reverted: guardrail: trips sent for a closer look 15.2%, band 0.5% to 3.0% |
| 2026-12-16 | 7 | rolling_ladder.good 35 → 30 | 69.14 → 69.16 | 69.25 → 68.48 | deal 0.58, ladder 0.80, good 38%, closer look 12.1%, n 1116 | reverted: not better by 1 |
| 2026-12-16 | 8 | price_curve.share_0 0.70 → 0.65 | 69.14 → 65.03 | 69.25 → 65.25 | deal 0.50, ladder 0.80, good 42%, closer look 8.8%, n 1116 | reverted: not better by 1 |
| 2026-12-16 | 9 | rolling_window_days 60 → 30 | 69.14 → 69.14 | 69.25 → 68.81 | deal 0.58, ladder 0.80, good 42%, closer look 12.2%, n 1116 | reverted: changes no decision up to its bound |
| 2026-12-16 | 10 | dayoff.candidate_threshold 70 → 72 | 69.14 → 67.02 | 69.25 → 66.52 | deal 0.54, ladder 0.80, good 42%, closer look 10.0%, n 1116 | reverted: not better by 1 |
| 2026-12-16 | 11 | price_curve.share_2 1.00 → 1.05 | 69.14 → 69.14 | 69.25 → 69.25 | deal 0.58, ladder 0.80, good 42%, closer look 12.2%, n 1116 | reverted: changes no decision up to its bound |
| 2026-12-16 | 12 | rolling_ladder.typical 55 → 50 | 69.14 → 67.13 | 69.25 → 67.67 | deal 0.54, ladder 0.80, good 42%, closer look 9.9%, n 1116 | reverted: not better by 1 |
| 2026-12-16 | 13 | weekend.candidate_threshold 70 → 72 | 69.14 → 69.02 | 69.25 → 69.25 | deal 0.58, ladder 0.80, good 42%, closer look 12.1%, n 1116 | reverted: not better by 1 |
| 2026-12-16 | night | 13 trials, 0 kept: no change | 69.14 → 69.14 | 69.25 → 69.25 | hindsight, 38 scan days 2026-11-09 to 2026-12-16 | |
| 2026-12-17 | 1 | price_curve.share_2 1.00 → 0.95 | 69.14 → 69.14 | 69.25 → 69.25 | deal 0.58, ladder 0.80, good 42%, closer look 12.2%, n 1116 | reverted: changes no decision up to its bound |
| 2026-12-17 | 2 | dayoff.candidate_threshold 70 → 72 | 69.14 → 67.02 | 69.25 → 66.52 | deal 0.54, ladder 0.80, good 42%, closer look 10.0%, n 1116 | reverted: not better by 1 |
| 2026-12-17 | 3 | price_curve.share_0 0.70 → 0.65 | 69.14 → 65.03 | 69.25 → 65.25 | deal 0.50, ladder 0.80, good 42%, closer look 8.8%, n 1116 | reverted: not better by 1 |
| 2026-12-17 | 4 | weekend.candidate_threshold 70 → 72 | 69.14 → 69.02 | 69.25 → 69.25 | deal 0.58, ladder 0.80, good 42%, closer look 12.1%, n 1116 | reverted: not better by 1 |
| 2026-12-17 | 5 | price_curve.share_1 0.85 → 0.80 | 69.14 → 63.23 | 69.25 → 64.56 | deal 0.47, ladder 0.80, good 42%, closer look 7.3%, n 1116 | reverted: not better by 1 |
| 2026-12-17 | 6 | rolling_ladder.typical 55 → 60 | 69.14 → 71.84 | 69.25 → 71.28 | deal 0.64, ladder 0.80, good 42%, closer look 15.2%, n 1116 | reverted: guardrail: trips sent for a closer look 15.2%, band 0.5% to 3.0% |
| 2026-12-17 | 7 | rolling_window_days 60 → 90 | 69.14 → 69.14 | 69.25 → 69.25 | deal 0.58, ladder 0.80, good 42%, closer look 12.2%, n 1116 | reverted: changes no decision up to its bound |
| 2026-12-17 | 8 | rolling_ladder.good 35 → 30 | 69.14 → 69.16 | 69.25 → 68.48 | deal 0.58, ladder 0.80, good 38%, closer look 12.1%, n 1116 | reverted: not better by 1 |
| 2026-12-17 | 9 | price_curve.share_2 1.00 → 1.05 | 69.14 → 69.14 | 69.25 → 69.25 | deal 0.58, ladder 0.80, good 42%, closer look 12.2%, n 1116 | reverted: changes no decision up to its bound |
| 2026-12-17 | 10 | weekend.candidate_threshold 70 → 66 | 69.14 → 69.27 | 69.25 → 70.04 | deal 0.59, ladder 0.80, good 42%, closer look 12.3%, n 1116 | reverted: guardrail: trips sent for a closer look 12.3%, band 0.5% to 3.0% |
| 2026-12-17 | 11 | dayoff.candidate_threshold 70 → 68 | 69.14 → 72.05 | 69.25 → 71.42 | deal 0.64, ladder 0.80, good 42%, closer look 15.4%, n 1116 | reverted: guardrail: trips sent for a closer look 15.4%, band 0.5% to 3.0% |
| 2026-12-17 | 12 | rolling_window_days 60 → 30 | 69.14 → 69.14 | 69.25 → 68.81 | deal 0.58, ladder 0.80, good 42%, closer look 12.2%, n 1116 | reverted: changes no decision up to its bound |
| 2026-12-17 | 13 | rolling_ladder.typical 55 → 50 | 69.14 → 67.13 | 69.25 → 67.67 | deal 0.54, ladder 0.80, good 42%, closer look 9.9%, n 1116 | reverted: not better by 1 |
| 2026-12-17 | night | 13 trials, 0 kept: no change | 69.14 → 69.14 | 69.25 → 69.25 | hindsight, 38 scan days 2026-11-09 to 2026-12-16 | |
| 2026-12-18 | 1 | price_curve.share_2 1.00 → 1.05 | 69.14 → 69.14 | 69.25 → 69.25 | deal 0.58, ladder 0.80, good 42%, closer look 12.2%, n 1116 | reverted: changes no decision up to its bound |
| 2026-12-18 | 2 | weekend.candidate_threshold 70 → 66 | 69.14 → 69.27 | 69.25 → 70.04 | deal 0.59, ladder 0.80, good 42%, closer look 12.3%, n 1116 | reverted: guardrail: trips sent for a closer look 12.3%, band 0.5% to 3.0% |
| 2026-12-18 | 3 | price_curve.share_1 0.85 → 0.80 | 69.14 → 63.23 | 69.25 → 64.56 | deal 0.47, ladder 0.80, good 42%, closer look 7.3%, n 1116 | reverted: not better by 1 |
| 2026-12-18 | 4 | rolling_ladder.good 35 → 30 | 69.14 → 69.16 | 69.25 → 68.48 | deal 0.58, ladder 0.80, good 38%, closer look 12.1%, n 1116 | reverted: not better by 1 |
| 2026-12-18 | 5 | dayoff.candidate_threshold 70 → 68 | 69.14 → 72.05 | 69.25 → 71.42 | deal 0.64, ladder 0.80, good 42%, closer look 15.4%, n 1116 | reverted: guardrail: trips sent for a closer look 15.4%, band 0.5% to 3.0% |
| 2026-12-18 | 6 | rolling_window_days 60 → 90 | 69.14 → 69.14 | 69.25 → 69.25 | deal 0.58, ladder 0.80, good 42%, closer look 12.2%, n 1116 | reverted: changes no decision up to its bound |
| 2026-12-18 | 7 | rolling_ladder.typical 55 → 50 | 69.14 → 67.13 | 69.25 → 67.67 | deal 0.54, ladder 0.80, good 42%, closer look 9.9%, n 1116 | reverted: not better by 1 |
| 2026-12-18 | 8 | price_curve.share_0 0.70 → 0.65 | 69.14 → 65.03 | 69.25 → 65.25 | deal 0.50, ladder 0.80, good 42%, closer look 8.8%, n 1116 | reverted: not better by 1 |
| 2026-12-18 | 9 | dayoff.candidate_threshold 70 → 72 | 69.14 → 67.02 | 69.25 → 66.52 | deal 0.54, ladder 0.80, good 42%, closer look 10.0%, n 1116 | reverted: not better by 1 |
| 2026-12-18 | 10 | rolling_ladder.typical 55 → 60 | 69.14 → 71.84 | 69.25 → 71.28 | deal 0.64, ladder 0.80, good 42%, closer look 15.2%, n 1116 | reverted: guardrail: trips sent for a closer look 15.2%, band 0.5% to 3.0% |
| 2026-12-18 | 11 | rolling_window_days 60 → 30 | 69.14 → 69.14 | 69.25 → 68.81 | deal 0.58, ladder 0.80, good 42%, closer look 12.2%, n 1116 | reverted: changes no decision up to its bound |
| 2026-12-18 | 12 | price_curve.share_2 1.00 → 0.95 | 69.14 → 69.14 | 69.25 → 69.25 | deal 0.58, ladder 0.80, good 42%, closer look 12.2%, n 1116 | reverted: changes no decision up to its bound |
| 2026-12-18 | 13 | weekend.candidate_threshold 70 → 72 | 69.14 → 69.02 | 69.25 → 69.25 | deal 0.58, ladder 0.80, good 42%, closer look 12.1%, n 1116 | reverted: not better by 1 |
| 2026-12-18 | night | 13 trials, 0 kept: no change | 69.14 → 69.14 | 69.25 → 69.25 | hindsight, 38 scan days 2026-11-09 to 2026-12-16 | |
| 2026-12-19 | 1 | dayoff.candidate_threshold 70 → 68 | 69.14 → 72.05 | 69.25 → 71.42 | deal 0.64, ladder 0.80, good 42%, closer look 15.4%, n 1116 | reverted: guardrail: trips sent for a closer look 15.4%, band 0.5% to 3.0% |
| 2026-12-19 | 2 | weekend.candidate_threshold 70 → 72 | 69.14 → 69.02 | 69.25 → 69.25 | deal 0.58, ladder 0.80, good 42%, closer look 12.1%, n 1116 | reverted: not better by 1 |
| 2026-12-19 | 3 | price_curve.share_2 1.00 → 0.95 | 69.14 → 69.14 | 69.25 → 69.25 | deal 0.58, ladder 0.80, good 42%, closer look 12.2%, n 1116 | reverted: changes no decision up to its bound |
| 2026-12-19 | 4 | price_curve.share_1 0.85 → 0.80 | 69.14 → 63.23 | 69.25 → 64.56 | deal 0.47, ladder 0.80, good 42%, closer look 7.3%, n 1116 | reverted: not better by 1 |
| 2026-12-19 | 5 | rolling_ladder.typical 55 → 50 | 69.14 → 67.13 | 69.25 → 67.67 | deal 0.54, ladder 0.80, good 42%, closer look 9.9%, n 1116 | reverted: not better by 1 |
| 2026-12-19 | 6 | rolling_window_days 60 → 30 | 69.14 → 69.14 | 69.25 → 68.81 | deal 0.58, ladder 0.80, good 42%, closer look 12.2%, n 1116 | reverted: changes no decision up to its bound |
| 2026-12-19 | 7 | price_curve.share_0 0.70 → 0.65 | 69.14 → 65.03 | 69.25 → 65.25 | deal 0.50, ladder 0.80, good 42%, closer look 8.8%, n 1116 | reverted: not better by 1 |
| 2026-12-19 | 8 | rolling_ladder.good 35 → 30 | 69.14 → 69.16 | 69.25 → 68.48 | deal 0.58, ladder 0.80, good 38%, closer look 12.1%, n 1116 | reverted: not better by 1 |
| 2026-12-19 | 9 | weekend.candidate_threshold 70 → 66 | 69.14 → 69.27 | 69.25 → 70.04 | deal 0.59, ladder 0.80, good 42%, closer look 12.3%, n 1116 | reverted: guardrail: trips sent for a closer look 12.3%, band 0.5% to 3.0% |
| 2026-12-19 | 10 | rolling_window_days 60 → 90 | 69.14 → 69.14 | 69.25 → 69.25 | deal 0.58, ladder 0.80, good 42%, closer look 12.2%, n 1116 | reverted: changes no decision up to its bound |
| 2026-12-19 | 11 | price_curve.share_2 1.00 → 1.05 | 69.14 → 69.14 | 69.25 → 69.25 | deal 0.58, ladder 0.80, good 42%, closer look 12.2%, n 1116 | reverted: changes no decision up to its bound |
| 2026-12-19 | 12 | dayoff.candidate_threshold 70 → 72 | 69.14 → 67.02 | 69.25 → 66.52 | deal 0.54, ladder 0.80, good 42%, closer look 10.0%, n 1116 | reverted: not better by 1 |
| 2026-12-19 | 13 | rolling_ladder.typical 55 → 60 | 69.14 → 71.84 | 69.25 → 71.28 | deal 0.64, ladder 0.80, good 42%, closer look 15.2%, n 1116 | reverted: guardrail: trips sent for a closer look 15.2%, band 0.5% to 3.0% |
| 2026-12-19 | night | 13 trials, 0 kept: no change | 69.14 → 69.14 | 69.25 → 69.25 | hindsight, 38 scan days 2026-11-09 to 2026-12-16 | |
| 2026-12-20 | 1 | dayoff.candidate_threshold 70 → 72 | 69.14 → 67.02 | 69.25 → 66.52 | deal 0.54, ladder 0.80, good 42%, closer look 10.0%, n 1116 | reverted: not better by 1 |
| 2026-12-20 | 2 | rolling_ladder.good 35 → 30 | 69.14 → 69.16 | 69.25 → 68.48 | deal 0.58, ladder 0.80, good 38%, closer look 12.1%, n 1116 | reverted: not better by 1 |
| 2026-12-20 | 3 | rolling_ladder.typical 55 → 50 | 69.14 → 67.13 | 69.25 → 67.67 | deal 0.54, ladder 0.80, good 42%, closer look 9.9%, n 1116 | reverted: not better by 1 |
| 2026-12-20 | 4 | price_curve.share_0 0.70 → 0.65 | 69.14 → 65.03 | 69.25 → 65.25 | deal 0.50, ladder 0.80, good 42%, closer look 8.8%, n 1116 | reverted: not better by 1 |
| 2026-12-20 | 5 | rolling_window_days 60 → 30 | 69.14 → 69.14 | 69.25 → 68.81 | deal 0.58, ladder 0.80, good 42%, closer look 12.2%, n 1116 | reverted: changes no decision up to its bound |
| 2026-12-20 | 6 | price_curve.share_1 0.85 → 0.80 | 69.14 → 63.23 | 69.25 → 64.56 | deal 0.47, ladder 0.80, good 42%, closer look 7.3%, n 1116 | reverted: not better by 1 |
| 2026-12-20 | 7 | weekend.candidate_threshold 70 → 66 | 69.14 → 69.27 | 69.25 → 70.04 | deal 0.59, ladder 0.80, good 42%, closer look 12.3%, n 1116 | reverted: guardrail: trips sent for a closer look 12.3%, band 0.5% to 3.0% |
| 2026-12-20 | 8 | price_curve.share_2 1.00 → 0.95 | 69.14 → 69.14 | 69.25 → 69.25 | deal 0.58, ladder 0.80, good 42%, closer look 12.2%, n 1116 | reverted: changes no decision up to its bound |
| 2026-12-20 | 9 | rolling_ladder.typical 55 → 60 | 69.14 → 71.84 | 69.25 → 71.28 | deal 0.64, ladder 0.80, good 42%, closer look 15.2%, n 1116 | reverted: guardrail: trips sent for a closer look 15.2%, band 0.5% to 3.0% |
| 2026-12-20 | 10 | dayoff.candidate_threshold 70 → 68 | 69.14 → 72.05 | 69.25 → 71.42 | deal 0.64, ladder 0.80, good 42%, closer look 15.4%, n 1116 | reverted: guardrail: trips sent for a closer look 15.4%, band 0.5% to 3.0% |
| 2026-12-20 | 11 | weekend.candidate_threshold 70 → 72 | 69.14 → 69.02 | 69.25 → 69.25 | deal 0.58, ladder 0.80, good 42%, closer look 12.1%, n 1116 | reverted: not better by 1 |
| 2026-12-20 | 12 | rolling_window_days 60 → 90 | 69.14 → 69.14 | 69.25 → 69.25 | deal 0.58, ladder 0.80, good 42%, closer look 12.2%, n 1116 | reverted: changes no decision up to its bound |
| 2026-12-20 | 13 | price_curve.share_2 1.00 → 1.05 | 69.14 → 69.14 | 69.25 → 69.25 | deal 0.58, ladder 0.80, good 42%, closer look 12.2%, n 1116 | reverted: changes no decision up to its bound |
| 2026-12-20 | night | 13 trials, 0 kept: no change | 69.14 → 69.14 | 69.25 → 69.25 | hindsight, 38 scan days 2026-11-09 to 2026-12-16 | |
| 2026-12-21 | 1 | weekend.candidate_threshold 70 → 66 | 69.14 → 69.27 | 69.25 → 70.04 | deal 0.59, ladder 0.80, good 42%, closer look 12.3%, n 1116 | reverted: guardrail: trips sent for a closer look 12.3%, band 0.5% to 3.0% |
| 2026-12-21 | 2 | rolling_ladder.typical 55 → 50 | 69.14 → 67.13 | 69.25 → 67.67 | deal 0.54, ladder 0.80, good 42%, closer look 9.9%, n 1116 | reverted: not better by 1 |
| 2026-12-21 | 3 | rolling_ladder.good 35 → 30 | 69.14 → 69.16 | 69.25 → 68.48 | deal 0.58, ladder 0.80, good 38%, closer look 12.1%, n 1116 | reverted: not better by 1 |
| 2026-12-21 | 4 | price_curve.share_1 0.85 → 0.80 | 69.14 → 63.23 | 69.25 → 64.56 | deal 0.47, ladder 0.80, good 42%, closer look 7.3%, n 1116 | reverted: not better by 1 |
| 2026-12-21 | 5 | rolling_window_days 60 → 90 | 69.14 → 69.14 | 69.25 → 69.25 | deal 0.58, ladder 0.80, good 42%, closer look 12.2%, n 1116 | reverted: changes no decision up to its bound |
| 2026-12-21 | 6 | price_curve.share_2 1.00 → 0.95 | 69.14 → 69.14 | 69.25 → 69.25 | deal 0.58, ladder 0.80, good 42%, closer look 12.2%, n 1116 | reverted: changes no decision up to its bound |
| 2026-12-21 | 7 | price_curve.share_0 0.70 → 0.65 | 69.14 → 65.03 | 69.25 → 65.25 | deal 0.50, ladder 0.80, good 42%, closer look 8.8%, n 1116 | reverted: not better by 1 |
| 2026-12-21 | 8 | dayoff.candidate_threshold 70 → 72 | 69.14 → 67.02 | 69.25 → 66.52 | deal 0.54, ladder 0.80, good 42%, closer look 10.0%, n 1116 | reverted: not better by 1 |
| 2026-12-21 | 9 | rolling_window_days 60 → 30 | 69.14 → 69.14 | 69.25 → 68.81 | deal 0.58, ladder 0.80, good 42%, closer look 12.2%, n 1116 | reverted: changes no decision up to its bound |
| 2026-12-21 | 10 | weekend.candidate_threshold 70 → 72 | 69.14 → 69.02 | 69.25 → 69.25 | deal 0.58, ladder 0.80, good 42%, closer look 12.1%, n 1116 | reverted: not better by 1 |
| 2026-12-21 | 11 | rolling_ladder.typical 55 → 60 | 69.14 → 71.84 | 69.25 → 71.28 | deal 0.64, ladder 0.80, good 42%, closer look 15.2%, n 1116 | reverted: guardrail: trips sent for a closer look 15.2%, band 0.5% to 3.0% |
| 2026-12-21 | 12 | dayoff.candidate_threshold 70 → 68 | 69.14 → 72.05 | 69.25 → 71.42 | deal 0.64, ladder 0.80, good 42%, closer look 15.4%, n 1116 | reverted: guardrail: trips sent for a closer look 15.4%, band 0.5% to 3.0% |
| 2026-12-21 | 13 | price_curve.share_2 1.00 → 1.05 | 69.14 → 69.14 | 69.25 → 69.25 | deal 0.58, ladder 0.80, good 42%, closer look 12.2%, n 1116 | reverted: changes no decision up to its bound |
| 2026-12-21 | night | 13 trials, 0 kept: no change | 69.14 → 69.14 | 69.25 → 69.25 | hindsight, 38 scan days 2026-11-09 to 2026-12-16 | |
| 2026-12-22 | 1 | weekend.candidate_threshold 70 → 72 | 69.14 → 69.02 | 69.25 → 69.25 | deal 0.58, ladder 0.80, good 42%, closer look 12.1%, n 1116 | reverted: not better by 1 |
| 2026-12-22 | 2 | rolling_ladder.typical 55 → 60 | 69.14 → 71.84 | 69.25 → 71.28 | deal 0.64, ladder 0.80, good 42%, closer look 15.2%, n 1116 | reverted: guardrail: trips sent for a closer look 15.2%, band 0.5% to 3.0% |
| 2026-12-22 | 3 | rolling_window_days 60 → 30 | 69.14 → 69.14 | 69.25 → 68.81 | deal 0.58, ladder 0.80, good 42%, closer look 12.2%, n 1116 | reverted: changes no decision up to its bound |
| 2026-12-22 | 4 | price_curve.share_1 0.85 → 0.80 | 69.14 → 63.23 | 69.25 → 64.56 | deal 0.47, ladder 0.80, good 42%, closer look 7.3%, n 1116 | reverted: not better by 1 |
| 2026-12-22 | 5 | dayoff.candidate_threshold 70 → 68 | 69.14 → 72.05 | 69.25 → 71.42 | deal 0.64, ladder 0.80, good 42%, closer look 15.4%, n 1116 | reverted: guardrail: trips sent for a closer look 15.4%, band 0.5% to 3.0% |
| 2026-12-22 | 6 | rolling_ladder.good 35 → 30 | 69.14 → 69.16 | 69.25 → 68.48 | deal 0.58, ladder 0.80, good 38%, closer look 12.1%, n 1116 | reverted: not better by 1 |
| 2026-12-22 | 7 | price_curve.share_2 1.00 → 0.95 | 69.14 → 69.14 | 69.25 → 69.25 | deal 0.58, ladder 0.80, good 42%, closer look 12.2%, n 1116 | reverted: changes no decision up to its bound |
| 2026-12-22 | 8 | price_curve.share_0 0.70 → 0.65 | 69.14 → 65.03 | 69.25 → 65.25 | deal 0.50, ladder 0.80, good 42%, closer look 8.8%, n 1116 | reverted: not better by 1 |
| 2026-12-22 | 9 | price_curve.share_2 1.00 → 1.05 | 69.14 → 69.14 | 69.25 → 69.25 | deal 0.58, ladder 0.80, good 42%, closer look 12.2%, n 1116 | reverted: changes no decision up to its bound |
| 2026-12-22 | 10 | rolling_ladder.typical 55 → 50 | 69.14 → 67.13 | 69.25 → 67.67 | deal 0.54, ladder 0.80, good 42%, closer look 9.9%, n 1116 | reverted: not better by 1 |
| 2026-12-22 | 11 | dayoff.candidate_threshold 70 → 72 | 69.14 → 67.02 | 69.25 → 66.52 | deal 0.54, ladder 0.80, good 42%, closer look 10.0%, n 1116 | reverted: not better by 1 |
| 2026-12-22 | 12 | rolling_window_days 60 → 90 | 69.14 → 69.14 | 69.25 → 69.25 | deal 0.58, ladder 0.80, good 42%, closer look 12.2%, n 1116 | reverted: changes no decision up to its bound |
| 2026-12-22 | 13 | weekend.candidate_threshold 70 → 66 | 69.14 → 69.27 | 69.25 → 70.04 | deal 0.59, ladder 0.80, good 42%, closer look 12.3%, n 1116 | reverted: guardrail: trips sent for a closer look 12.3%, band 0.5% to 3.0% |
| 2026-12-22 | night | 13 trials, 0 kept: no change | 69.14 → 69.14 | 69.25 → 69.25 | hindsight, 38 scan days 2026-11-09 to 2026-12-16 | |
| 2026-12-23 | 1 | rolling_ladder.good 35 → 30 | 69.14 → 69.16 | 69.25 → 68.48 | deal 0.58, ladder 0.80, good 38%, closer look 12.1%, n 1116 | reverted: not better by 1 |
| 2026-12-23 | 2 | price_curve.share_1 0.85 → 0.80 | 69.14 → 63.23 | 69.25 → 64.56 | deal 0.47, ladder 0.80, good 42%, closer look 7.3%, n 1116 | reverted: not better by 1 |
| 2026-12-23 | 3 | rolling_window_days 60 → 90 | 69.14 → 69.14 | 69.25 → 69.25 | deal 0.58, ladder 0.80, good 42%, closer look 12.2%, n 1116 | reverted: changes no decision up to its bound |
| 2026-12-23 | 4 | price_curve.share_0 0.70 → 0.65 | 69.14 → 65.03 | 69.25 → 65.25 | deal 0.50, ladder 0.80, good 42%, closer look 8.8%, n 1116 | reverted: not better by 1 |
| 2026-12-23 | 5 | dayoff.candidate_threshold 70 → 72 | 69.14 → 67.02 | 69.25 → 66.52 | deal 0.54, ladder 0.80, good 42%, closer look 10.0%, n 1116 | reverted: not better by 1 |
| 2026-12-23 | 6 | weekend.candidate_threshold 70 → 72 | 69.14 → 69.02 | 69.25 → 69.25 | deal 0.58, ladder 0.80, good 42%, closer look 12.1%, n 1116 | reverted: not better by 1 |
| 2026-12-23 | 7 | rolling_ladder.typical 55 → 60 | 69.14 → 71.84 | 69.25 → 71.28 | deal 0.64, ladder 0.80, good 42%, closer look 15.2%, n 1116 | reverted: guardrail: trips sent for a closer look 15.2%, band 0.5% to 3.0% |
| 2026-12-23 | 8 | price_curve.share_2 1.00 → 1.05 | 69.14 → 69.14 | 69.25 → 69.25 | deal 0.58, ladder 0.80, good 42%, closer look 12.2%, n 1116 | reverted: changes no decision up to its bound |
| 2026-12-23 | 9 | dayoff.candidate_threshold 70 → 68 | 69.14 → 72.05 | 69.25 → 71.42 | deal 0.64, ladder 0.80, good 42%, closer look 15.4%, n 1116 | reverted: guardrail: trips sent for a closer look 15.4%, band 0.5% to 3.0% |
| 2026-12-23 | 10 | rolling_window_days 60 → 30 | 69.14 → 69.14 | 69.25 → 68.81 | deal 0.58, ladder 0.80, good 42%, closer look 12.2%, n 1116 | reverted: changes no decision up to its bound |
| 2026-12-23 | 11 | weekend.candidate_threshold 70 → 66 | 69.14 → 69.27 | 69.25 → 70.04 | deal 0.59, ladder 0.80, good 42%, closer look 12.3%, n 1116 | reverted: guardrail: trips sent for a closer look 12.3%, band 0.5% to 3.0% |
| 2026-12-23 | 12 | price_curve.share_2 1.00 → 0.95 | 69.14 → 69.14 | 69.25 → 69.25 | deal 0.58, ladder 0.80, good 42%, closer look 12.2%, n 1116 | reverted: changes no decision up to its bound |
| 2026-12-23 | 13 | rolling_ladder.typical 55 → 50 | 69.14 → 67.13 | 69.25 → 67.67 | deal 0.54, ladder 0.80, good 42%, closer look 9.9%, n 1116 | reverted: not better by 1 |
| 2026-12-23 | night | 13 trials, 0 kept: no change | 69.14 → 69.14 | 69.25 → 69.25 | hindsight, 38 scan days 2026-11-09 to 2026-12-16 | |
| 2026-12-24 | 1 | rolling_ladder.typical 55 → 50 | 69.06 → 67.17 | 65.05 → 63.75 | deal 0.56, ladder 0.79, good 42%, closer look 10.0%, n 1350 | reverted: not better by 1 |
| 2026-12-24 | 2 | price_curve.share_1 0.85 → 0.80 | 69.06 → 63.41 | 65.05 → 61.55 | deal 0.48, ladder 0.79, good 42%, closer look 7.6%, n 1350 | reverted: not better by 1 |
| 2026-12-24 | 3 | price_curve.share_2 1.00 → 0.95 | 69.06 → 69.06 | 65.05 → 65.05 | deal 0.59, ladder 0.79, good 42%, closer look 12.2%, n 1350 | reverted: changes no decision up to its bound |
| 2026-12-24 | 4 | weekend.candidate_threshold 70 → 68 | 69.06 → 69.16 | 65.05 → 65.77 | deal 0.60, ladder 0.79, good 42%, closer look 12.3%, n 1350 | reverted: guardrail: trips sent for a closer look 12.3%, band 0.5% to 3.0% |
| 2026-12-24 | 5 | rolling_ladder.good 35 → 30 | 69.06 → 68.90 | 65.05 → 64.84 | deal 0.59, ladder 0.79, good 38%, closer look 12.0%, n 1350 | reverted: not better by 1 |
| 2026-12-24 | 6 | dayoff.candidate_threshold 70 → 72 | 69.06 → 66.83 | 65.05 → 63.58 | deal 0.55, ladder 0.79, good 42%, closer look 9.9%, n 1350 | reverted: not better by 1 |
| 2026-12-24 | 7 | rolling_window_days 60 → 30 | 69.06 → 69.26 | 65.05 → 62.41 | deal 0.60, ladder 0.79, good 41%, closer look 12.4%, n 1350 | reverted: guardrail: trips sent for a closer look 12.4%, band 0.5% to 3.0% |
| 2026-12-24 | 8 | price_curve.share_0 0.70 → 0.65 | 69.06 → 65.16 | 65.05 → 62.50 | deal 0.52, ladder 0.79, good 42%, closer look 9.0%, n 1350 | reverted: not better by 1 |
| 2026-12-24 | 9 | weekend.candidate_threshold 70 → 72 | 69.06 → 68.96 | 65.05 → 65.05 | deal 0.59, ladder 0.79, good 42%, closer look 12.2%, n 1350 | reverted: not better by 1 |
| 2026-12-24 | 10 | price_curve.share_2 1.00 → 1.05 | 69.06 → 69.06 | 65.05 → 65.05 | deal 0.59, ladder 0.79, good 42%, closer look 12.2%, n 1350 | reverted: changes no decision up to its bound |
| 2026-12-24 | 11 | rolling_ladder.typical 55 → 60 | 69.06 → 72.03 | 65.05 → 66.01 | deal 0.65, ladder 0.79, good 42%, closer look 15.3%, n 1350 | reverted: guardrail: trips sent for a closer look 15.3%, band 0.5% to 3.0% |
| 2026-12-24 | 12 | rolling_window_days 60 → 90 | 69.06 → 69.06 | 65.05 → 65.05 | deal 0.59, ladder 0.79, good 42%, closer look 12.2%, n 1350 | reverted: changes no decision up to its bound |
| 2026-12-24 | 13 | dayoff.candidate_threshold 70 → 68 | 69.06 → 72.17 | 65.05 → 65.36 | deal 0.66, ladder 0.79, good 42%, closer look 15.8%, n 1350 | reverted: guardrail: trips sent for a closer look 15.8%, band 0.5% to 3.0% |
| 2026-12-24 | night | 13 trials, 0 kept: no change | 69.06 → 69.06 | 65.05 → 65.05 | hindsight, 40 scan days 2026-11-09 to 2026-12-24 | |
| 2026-12-25 | 1 | rolling_ladder.typical 55 → 60 | 68.81 → 71.38 | 65.73 → 66.47 | deal 0.65, ladder 0.78, good 41%, closer look 15.6%, n 1428 | reverted: guardrail: trips sent for a closer look 15.6%, band 0.5% to 3.0% |
| 2026-12-25 | 2 | price_curve.share_2 1.00 → 0.95 | 68.81 → 68.81 | 65.73 → 65.73 | deal 0.60, ladder 0.78, good 41%, closer look 12.3%, n 1428 | reverted: changes no decision up to its bound |
| 2026-12-25 | 3 | price_curve.share_1 0.85 → 0.80 | 68.81 → 63.02 | 65.73 → 63.23 | deal 0.48, ladder 0.78, good 41%, closer look 7.6%, n 1428 | reverted: not better by 1 |
| 2026-12-25 | 4 | weekend.candidate_threshold 70 → 72 | 68.81 → 68.71 | 65.73 → 65.73 | deal 0.59, ladder 0.78, good 41%, closer look 12.2%, n 1428 | reverted: not better by 1 |
| 2026-12-25 | 5 | rolling_window_days 60 → 30 | 68.81 → 69.00 | 65.73 → 63.42 | deal 0.60, ladder 0.78, good 41%, closer look 12.5%, n 1428 | reverted: guardrail: trips sent for a closer look 12.5%, band 0.5% to 3.0% |
| 2026-12-25 | 6 | dayoff.candidate_threshold 70 → 72 | 68.81 → 66.59 | 65.73 → 64.72 | deal 0.55, ladder 0.78, good 41%, closer look 10.1%, n 1428 | reverted: not better by 1 |
| 2026-12-25 | 7 | price_curve.share_0 0.70 → 0.65 | 68.81 → 64.88 | 65.73 → 63.00 | deal 0.52, ladder 0.78, good 41%, closer look 9.1%, n 1428 | reverted: not better by 1 |
| 2026-12-25 | 8 | rolling_ladder.good 35 → 30 | 68.81 → 68.66 | 65.73 → 66.56 | deal 0.59, ladder 0.78, good 38%, closer look 12.1%, n 1428 | reverted: not better by 1 |
| 2026-12-25 | 9 | rolling_ladder.typical 55 → 50 | 68.81 → 66.91 | 65.73 → 64.39 | deal 0.56, ladder 0.78, good 41%, closer look 10.2%, n 1428 | reverted: not better by 1 |
| 2026-12-25 | 10 | weekend.candidate_threshold 70 → 68 | 68.81 → 69.01 | 65.73 → 66.31 | deal 0.60, ladder 0.78, good 41%, closer look 12.5%, n 1428 | reverted: guardrail: trips sent for a closer look 12.5%, band 0.5% to 3.0% |
| 2026-12-25 | 11 | price_curve.share_2 1.00 → 1.05 | 68.81 → 68.81 | 65.73 → 65.73 | deal 0.60, ladder 0.78, good 41%, closer look 12.3%, n 1428 | reverted: changes no decision up to its bound |
| 2026-12-25 | 12 | dayoff.candidate_threshold 70 → 68 | 68.81 → 71.36 | 65.73 → 66.20 | deal 0.65, ladder 0.78, good 41%, closer look 15.9%, n 1428 | reverted: guardrail: trips sent for a closer look 15.9%, band 0.5% to 3.0% |
| 2026-12-25 | 13 | rolling_window_days 60 → 90 | 68.81 → 68.81 | 65.73 → 65.73 | deal 0.60, ladder 0.78, good 41%, closer look 12.3%, n 1428 | reverted: changes no decision up to its bound |
| 2026-12-25 | night | 13 trials, 0 kept: no change | 68.81 → 68.81 | 65.73 → 65.73 | hindsight, 41 scan days 2026-11-09 to 2026-12-25 | |
| 2026-12-26 | 1 | rolling_window_days 60 → 30 | 68.81 → 69.00 | 65.73 → 63.42 | deal 0.60, ladder 0.78, good 41%, closer look 12.5%, n 1428 | reverted: guardrail: trips sent for a closer look 12.5%, band 0.5% to 3.0% |
| 2026-12-26 | 2 | price_curve.share_2 1.00 → 1.05 | 68.81 → 68.81 | 65.73 → 65.73 | deal 0.60, ladder 0.78, good 41%, closer look 12.3%, n 1428 | reverted: changes no decision up to its bound |
| 2026-12-26 | 3 | dayoff.candidate_threshold 70 → 68 | 68.81 → 71.36 | 65.73 → 66.20 | deal 0.65, ladder 0.78, good 41%, closer look 15.9%, n 1428 | reverted: guardrail: trips sent for a closer look 15.9%, band 0.5% to 3.0% |
| 2026-12-26 | 4 | weekend.candidate_threshold 70 → 72 | 68.81 → 68.71 | 65.73 → 65.73 | deal 0.59, ladder 0.78, good 41%, closer look 12.2%, n 1428 | reverted: not better by 1 |
| 2026-12-26 | 5 | rolling_ladder.typical 55 → 50 | 68.81 → 66.91 | 65.73 → 64.39 | deal 0.56, ladder 0.78, good 41%, closer look 10.2%, n 1428 | reverted: not better by 1 |
| 2026-12-26 | 6 | price_curve.share_1 0.85 → 0.80 | 68.81 → 63.02 | 65.73 → 63.23 | deal 0.48, ladder 0.78, good 41%, closer look 7.6%, n 1428 | reverted: not better by 1 |
| 2026-12-26 | 7 | rolling_ladder.good 35 → 30 | 68.81 → 68.66 | 65.73 → 66.56 | deal 0.59, ladder 0.78, good 38%, closer look 12.1%, n 1428 | reverted: not better by 1 |
| 2026-12-26 | 8 | price_curve.share_0 0.70 → 0.65 | 68.81 → 64.88 | 65.73 → 63.00 | deal 0.52, ladder 0.78, good 41%, closer look 9.1%, n 1428 | reverted: not better by 1 |
| 2026-12-26 | 9 | rolling_window_days 60 → 90 | 68.81 → 68.81 | 65.73 → 65.73 | deal 0.60, ladder 0.78, good 41%, closer look 12.3%, n 1428 | reverted: changes no decision up to its bound |
| 2026-12-26 | 10 | rolling_ladder.typical 55 → 60 | 68.81 → 71.38 | 65.73 → 66.47 | deal 0.65, ladder 0.78, good 41%, closer look 15.6%, n 1428 | reverted: guardrail: trips sent for a closer look 15.6%, band 0.5% to 3.0% |
| 2026-12-26 | 11 | weekend.candidate_threshold 70 → 68 | 68.81 → 69.01 | 65.73 → 66.31 | deal 0.60, ladder 0.78, good 41%, closer look 12.5%, n 1428 | reverted: guardrail: trips sent for a closer look 12.5%, band 0.5% to 3.0% |
| 2026-12-26 | 12 | price_curve.share_2 1.00 → 0.95 | 68.81 → 68.81 | 65.73 → 65.73 | deal 0.60, ladder 0.78, good 41%, closer look 12.3%, n 1428 | reverted: changes no decision up to its bound |
| 2026-12-26 | 13 | dayoff.candidate_threshold 70 → 72 | 68.81 → 66.59 | 65.73 → 64.72 | deal 0.55, ladder 0.78, good 41%, closer look 10.1%, n 1428 | reverted: not better by 1 |
| 2026-12-26 | night | 13 trials, 0 kept: no change | 68.81 → 68.81 | 65.73 → 65.73 | hindsight, 41 scan days 2026-11-09 to 2026-12-25 | |
| 2026-12-27 | 1 | rolling_window_days 60 → 90 | 68.02 → 68.02 | 65.38 → 65.38 | deal 0.59, ladder 0.77, good 39%, closer look 11.9%, n 1661 | reverted: changes no decision up to its bound |
| 2026-12-27 | 2 | dayoff.candidate_threshold 70 → 68 | 68.02 → 70.13 | 65.38 → 65.98 | deal 0.63, ladder 0.77, good 39%, closer look 15.2%, n 1661 | reverted: guardrail: trips sent for a closer look 15.2%, band 0.5% to 3.0% |
| 2026-12-27 | 3 | price_curve.share_2 1.00 → 1.05 | 68.02 → 68.02 | 65.38 → 65.38 | deal 0.59, ladder 0.77, good 39%, closer look 11.9%, n 1661 | reverted: changes no decision up to its bound |
| 2026-12-27 | 4 | rolling_ladder.good 35 → 30 | 68.02 → 67.62 | 65.38 → 65.79 | deal 0.58, ladder 0.77, good 35%, closer look 11.7%, n 1661 | reverted: not better by 1 |
| 2026-12-27 | 5 | price_curve.share_1 0.85 → 0.80 | 68.02 → 62.60 | 65.38 → 63.57 | deal 0.48, ladder 0.77, good 39%, closer look 7.5%, n 1661 | reverted: not better by 1 |
| 2026-12-27 | 6 | price_curve.share_0 0.70 → 0.65 | 68.02 → 64.06 | 65.38 → 62.63 | deal 0.51, ladder 0.77, good 39%, closer look 8.8%, n 1661 | reverted: not better by 1 |
| 2026-12-27 | 7 | rolling_ladder.typical 55 → 60 | 68.02 → 70.14 | 65.38 → 66.81 | deal 0.63, ladder 0.77, good 39%, closer look 14.8%, n 1661 | reverted: guardrail: trips sent for a closer look 14.8%, band 0.5% to 3.0% |
| 2026-12-27 | 8 | weekend.candidate_threshold 70 → 72 | 68.02 → 67.93 | 65.38 → 65.38 | deal 0.59, ladder 0.77, good 39%, closer look 11.9%, n 1661 | reverted: not better by 1 |
| 2026-12-27 | 9 | price_curve.share_2 1.00 → 0.95 | 68.02 → 68.02 | 65.38 → 65.38 | deal 0.59, ladder 0.77, good 39%, closer look 11.9%, n 1661 | reverted: changes no decision up to its bound |
| 2026-12-27 | 10 | rolling_window_days 60 → 30 | 68.02 → 68.14 | 65.38 → 64.55 | deal 0.59, ladder 0.77, good 39%, closer look 12.1%, n 1661 | reverted: guardrail: trips called good or better 38.6%, band 5.0% to 30.0% |
| 2026-12-27 | 11 | rolling_ladder.typical 55 → 50 | 68.02 → 66.09 | 65.38 → 64.69 | deal 0.55, ladder 0.77, good 39%, closer look 9.8%, n 1661 | reverted: not better by 1 |
| 2026-12-27 | 12 | weekend.candidate_threshold 70 → 68 | 68.02 → 68.20 | 65.38 → 66.28 | deal 0.59, ladder 0.77, good 39%, closer look 12.0%, n 1661 | reverted: guardrail: trips sent for a closer look 12.0%, band 0.5% to 3.0% |
| 2026-12-27 | 13 | dayoff.candidate_threshold 70 → 72 | 68.02 → 65.81 | 65.38 → 63.95 | deal 0.54, ladder 0.77, good 39%, closer look 9.8%, n 1661 | reverted: not better by 1 |
| 2026-12-27 | night | 13 trials, 0 kept: no change | 68.02 → 68.02 | 65.38 → 65.38 | hindsight, 43 scan days 2026-11-09 to 2026-12-27 | |
| 2026-12-28 | 1 | price_curve.share_0 0.70 → 0.65 | 67.22 → 63.02 | 67.79 → 64.97 | deal 0.51, ladder 0.75, good 39%, closer look 9.3%, n 1780 | reverted: not better by 1 |
| 2026-12-28 | 2 | weekend.candidate_threshold 70 → 68 | 67.22 → 67.39 | 67.79 → 68.91 | deal 0.60, ladder 0.75, good 39%, closer look 12.6%, n 1780 | reverted: guardrail: trips sent for a closer look 12.6%, band 0.5% to 3.0% |
| 2026-12-28 | 3 | dayoff.candidate_threshold 70 → 68 | 67.22 → 68.96 | 67.79 → 68.09 | deal 0.63, ladder 0.75, good 39%, closer look 15.7%, n 1780 | reverted: guardrail: trips sent for a closer look 15.7%, band 0.5% to 3.0% |
| 2026-12-28 | 4 | rolling_ladder.typical 55 → 60 | 67.22 → 69.10 | 67.79 → 69.17 | deal 0.63, ladder 0.75, good 39%, closer look 15.4%, n 1780 | reverted: guardrail: trips sent for a closer look 15.4%, band 0.5% to 3.0% |
| 2026-12-28 | 5 | price_curve.share_2 1.00 → 0.95 | 67.22 → 67.22 | 67.79 → 67.79 | deal 0.60, ladder 0.75, good 39%, closer look 12.5%, n 1780 | reverted: changes no decision up to its bound |
| 2026-12-28 | 6 | rolling_window_days 60 → 90 | 67.22 → 67.22 | 67.79 → 67.79 | deal 0.60, ladder 0.75, good 39%, closer look 12.5%, n 1780 | reverted: changes no decision up to its bound |
| 2026-12-28 | 7 | rolling_ladder.good 35 → 30 | 67.22 → 66.89 | 67.79 → 67.82 | deal 0.59, ladder 0.75, good 35%, closer look 12.2%, n 1780 | reverted: not better by 1 |
| 2026-12-28 | 8 | price_curve.share_1 0.85 → 0.80 | 67.22 → 61.94 | 67.79 → 66.11 | deal 0.49, ladder 0.75, good 39%, closer look 8.0%, n 1780 | reverted: not better by 1 |
| 2026-12-28 | 9 | dayoff.candidate_threshold 70 → 72 | 67.22 → 64.92 | 67.79 → 66.31 | deal 0.55, ladder 0.75, good 39%, closer look 10.2%, n 1780 | reverted: not better by 1 |
| 2026-12-28 | 10 | price_curve.share_2 1.00 → 1.05 | 67.22 → 67.22 | 67.79 → 67.79 | deal 0.60, ladder 0.75, good 39%, closer look 12.5%, n 1780 | reverted: changes no decision up to its bound |
| 2026-12-28 | 11 | rolling_window_days 60 → 30 | 67.22 → 67.38 | 67.79 → 68.08 | deal 0.60, ladder 0.75, good 39%, closer look 12.8%, n 1780 | reverted: guardrail: trips called good or better 38.9%, band 5.0% to 30.0% |
| 2026-12-28 | 12 | rolling_ladder.typical 55 → 50 | 67.22 → 65.37 | 67.79 → 66.98 | deal 0.56, ladder 0.75, good 39%, closer look 10.4%, n 1780 | reverted: not better by 1 |
| 2026-12-28 | 13 | weekend.candidate_threshold 70 → 72 | 67.22 → 67.14 | 67.79 → 67.79 | deal 0.59, ladder 0.75, good 39%, closer look 12.5%, n 1780 | reverted: not better by 1 |
| 2026-12-28 | night | 13 trials, 0 kept: no change | 67.22 → 67.22 | 67.79 → 67.79 | hindsight, 44 scan days 2026-11-09 to 2026-12-28 | |
| 2026-12-29 | 1 | price_curve.share_1 0.85 → 0.80 | 66.57 → 61.33 | 68.08 → 66.87 | deal 0.48, ladder 0.74, good 38%, closer look 7.8%, n 1865 | reverted: not better by 1 |
| 2026-12-29 | 2 | weekend.candidate_threshold 70 → 72 | 66.57 → 66.48 | 68.08 → 68.08 | deal 0.59, ladder 0.74, good 38%, closer look 12.2%, n 1865 | reverted: not better by 1 |
| 2026-12-29 | 3 | dayoff.candidate_threshold 70 → 72 | 66.57 → 64.28 | 68.08 → 67.18 | deal 0.54, ladder 0.74, good 38%, closer look 10.0%, n 1865 | reverted: not better by 1 |
| 2026-12-29 | 4 | rolling_window_days 60 → 30 | 66.57 → 66.48 | 68.08 → 69.12 | deal 0.59, ladder 0.74, good 38%, closer look 12.4%, n 1865 | reverted: guardrail: trips called good or better 38.3%, band 5.0% to 30.0% |
| 2026-12-29 | 5 | price_curve.share_2 1.00 → 1.05 | 66.57 → 66.57 | 68.08 → 68.08 | deal 0.59, ladder 0.74, good 38%, closer look 12.2%, n 1865 | reverted: changes no decision up to its bound |
| 2026-12-29 | 6 | price_curve.share_0 0.70 → 0.65 | 66.57 → 62.33 | 68.08 → 65.87 | deal 0.50, ladder 0.74, good 38%, closer look 9.1%, n 1865 | reverted: not better by 1 |
| 2026-12-29 | 7 | rolling_ladder.typical 55 → 60 | 66.57 → 68.51 | 68.08 → 69.22 | deal 0.63, ladder 0.74, good 38%, closer look 15.0%, n 1865 | reverted: guardrail: trips sent for a closer look 15.0%, band 0.5% to 3.0% |
| 2026-12-29 | 8 | rolling_ladder.good 35 → 30 | 66.57 → 66.31 | 68.08 → 68.30 | deal 0.58, ladder 0.75, good 34%, closer look 11.9%, n 1865 | reverted: not better by 1 |
| 2026-12-29 | 9 | weekend.candidate_threshold 70 → 68 | 66.57 → 66.72 | 68.08 → 69.03 | deal 0.59, ladder 0.74, good 38%, closer look 12.3%, n 1865 | reverted: guardrail: trips sent for a closer look 12.3%, band 0.5% to 3.0% |
| 2026-12-29 | 10 | dayoff.candidate_threshold 70 → 68 | 66.57 → 68.44 | 68.08 → 68.15 | deal 0.62, ladder 0.74, good 38%, closer look 15.4%, n 1865 | reverted: guardrail: trips sent for a closer look 15.4%, band 0.5% to 3.0% |
| 2026-12-29 | 11 | price_curve.share_2 1.00 → 0.95 | 66.57 → 66.57 | 68.08 → 68.08 | deal 0.59, ladder 0.74, good 38%, closer look 12.2%, n 1865 | reverted: changes no decision up to its bound |
| 2026-12-29 | 12 | rolling_window_days 60 → 90 | 66.57 → 66.57 | 68.08 → 68.08 | deal 0.59, ladder 0.74, good 38%, closer look 12.2%, n 1865 | reverted: changes no decision up to its bound |
| 2026-12-29 | 13 | rolling_ladder.typical 55 → 50 | 66.57 → 64.80 | 68.08 → 67.47 | deal 0.55, ladder 0.74, good 38%, closer look 10.1%, n 1865 | reverted: not better by 1 |
| 2026-12-29 | night | 13 trials, 0 kept: no change | 66.57 → 66.57 | 68.08 → 68.08 | hindsight, 45 scan days 2026-11-09 to 2026-12-29 | |
| 2026-12-30 | 1 | price_curve.share_2 1.00 → 0.95 | 66.04 → 66.04 | 70.42 → 70.42 | deal 0.59, ladder 0.74, good 37%, closer look 12.1%, n 2021 | reverted: changes no decision up to its bound |
| 2026-12-30 | 2 | weekend.candidate_threshold 70 → 72 | 66.04 → 65.97 | 70.42 → 70.42 | deal 0.58, ladder 0.74, good 37%, closer look 12.0%, n 2021 | reverted: not better by 1 |
| 2026-12-30 | 3 | rolling_ladder.good 35 → 30 | 66.04 → 65.75 | 70.42 → 70.86 | deal 0.58, ladder 0.74, good 33%, closer look 11.6%, n 2021 | reverted: not better by 1 |
| 2026-12-30 | 4 | price_curve.share_0 0.70 → 0.65 | 66.04 → 62.34 | 70.42 → 68.00 | deal 0.51, ladder 0.74, good 37%, closer look 9.1%, n 2021 | reverted: not better by 1 |
| 2026-12-30 | 5 | rolling_window_days 60 → 90 | 66.04 → 66.04 | 70.42 → 70.42 | deal 0.59, ladder 0.74, good 37%, closer look 12.1%, n 2021 | reverted: changes no decision up to its bound |
| 2026-12-30 | 6 | rolling_ladder.typical 55 → 50 | 66.04 → 64.44 | 70.42 → 69.54 | deal 0.55, ladder 0.74, good 37%, closer look 10.0%, n 2021 | reverted: not better by 1 |
| 2026-12-30 | 7 | price_curve.share_1 0.85 → 0.80 | 66.04 → 61.30 | 70.42 → 69.00 | deal 0.49, ladder 0.74, good 37%, closer look 7.8%, n 2021 | reverted: not better by 1 |
| 2026-12-30 | 8 | dayoff.candidate_threshold 70 → 68 | 66.04 → 67.58 | 70.42 → 70.53 | deal 0.62, ladder 0.74, good 37%, closer look 15.2%, n 2021 | reverted: guardrail: trips sent for a closer look 15.2%, band 0.5% to 3.0% |
| 2026-12-30 | 9 | rolling_ladder.typical 55 → 60 | 66.04 → 67.82 | 70.42 → 71.39 | deal 0.62, ladder 0.74, good 37%, closer look 14.9%, n 2021 | reverted: guardrail: trips sent for a closer look 14.9%, band 0.5% to 3.0% |
| 2026-12-30 | 10 | rolling_window_days 60 → 30 | 66.04 → 65.59 | 70.42 → 71.41 | deal 0.58, ladder 0.73, good 37%, closer look 12.1%, n 2021 | reverted: guardrail: trips called good or better 37.5%, band 5.0% to 30.0% |
| 2026-12-30 | 11 | price_curve.share_2 1.00 → 1.05 | 66.04 → 66.04 | 70.42 → 70.42 | deal 0.59, ladder 0.74, good 37%, closer look 12.1%, n 2021 | reverted: changes no decision up to its bound |
| 2026-12-30 | 12 | dayoff.candidate_threshold 70 → 72 | 66.04 → 64.05 | 70.42 → 69.62 | deal 0.55, ladder 0.74, good 37%, closer look 10.0%, n 2021 | reverted: not better by 1 |
| 2026-12-30 | 13 | weekend.candidate_threshold 70 → 68 | 66.04 → 66.33 | 70.42 → 71.14 | deal 0.59, ladder 0.74, good 37%, closer look 12.3%, n 2021 | reverted: guardrail: trips sent for a closer look 12.3%, band 0.5% to 3.0% |
| 2026-12-30 | night | 13 trials, 0 kept: no change | 66.04 → 66.04 | 70.42 → 70.42 | hindsight, 46 scan days 2026-11-09 to 2026-12-30 | |
| 2026-12-31 | 1 | price_curve.share_2 1.00 → 1.05 | 63.89 → 63.89 | 69.19 → 69.19 | deal 0.57, ladder 0.71, good 37%, closer look 12.5%, n 2156 | reverted: changes no decision up to its bound |
| 2026-12-31 | 2 | rolling_ladder.good 35 → 30 | 63.89 → 63.82 | 69.19 → 69.36 | deal 0.56, ladder 0.71, good 34%, closer look 12.1%, n 2156 | reverted: not better by 1 |
| 2026-12-31 | 3 | rolling_ladder.typical 55 → 60 | 63.89 → 65.48 | 69.19 → 70.62 | deal 0.60, ladder 0.71, good 37%, closer look 15.3%, n 2156 | reverted: guardrail: trips sent for a closer look 15.3%, band 0.5% to 3.0% |
| 2026-12-31 | 4 | dayoff.candidate_threshold 70 → 72 | 63.89 → 62.30 | 69.19 → 68.20 | deal 0.54, ladder 0.71, good 37%, closer look 10.5%, n 2156 | reverted: not better by 1 |
| 2026-12-31 | 5 | rolling_window_days 60 → 90 | 63.89 → 63.89 | 69.19 → 69.19 | deal 0.57, ladder 0.71, good 37%, closer look 12.5%, n 2156 | reverted: changes no decision up to its bound |
| 2026-12-31 | 6 | price_curve.share_1 0.85 → 0.80 | 63.89 → 59.98 | 69.19 → 68.00 | deal 0.49, ladder 0.71, good 37%, closer look 8.3%, n 2156 | reverted: not better by 1 |
| 2026-12-31 | 7 | weekend.candidate_threshold 70 → 68 | 63.89 → 64.24 | 69.19 → 69.86 | deal 0.57, ladder 0.71, good 37%, closer look 12.8%, n 2156 | reverted: guardrail: trips sent for a closer look 12.8%, band 0.5% to 3.0% |
| 2026-12-31 | 8 | price_curve.share_0 0.70 → 0.65 | 63.89 → 60.77 | 69.19 → 66.47 | deal 0.50, ladder 0.71, good 37%, closer look 9.7%, n 2156 | reverted: not better by 1 |
| 2026-12-31 | 9 | rolling_window_days 60 → 30 | 63.89 → 63.12 | 69.19 → 70.31 | deal 0.56, ladder 0.70, good 38%, closer look 12.6%, n 2156 | reverted: guardrail: trips called good or better 37.7%, band 5.0% to 30.0% |
| 2026-12-31 | 10 | price_curve.share_2 1.00 → 0.95 | 63.89 → 63.89 | 69.19 → 69.19 | deal 0.57, ladder 0.71, good 37%, closer look 12.5%, n 2156 | reverted: changes no decision up to its bound |
| 2026-12-31 | 11 | dayoff.candidate_threshold 70 → 68 | 63.89 → 65.20 | 69.19 → 69.74 | deal 0.59, ladder 0.71, good 37%, closer look 15.5%, n 2156 | reverted: guardrail: trips sent for a closer look 15.5%, band 0.5% to 3.0% |
| 2026-12-31 | 12 | weekend.candidate_threshold 70 → 72 | 63.89 → 63.81 | 69.19 → 69.19 | deal 0.57, ladder 0.71, good 37%, closer look 12.5%, n 2156 | reverted: not better by 1 |
| 2026-12-31 | 13 | rolling_ladder.typical 55 → 50 | 63.89 → 62.45 | 69.19 → 68.11 | deal 0.54, ladder 0.71, good 37%, closer look 10.5%, n 2156 | reverted: not better by 1 |
| 2026-12-31 | night | 13 trials, 0 kept: no change | 63.89 → 63.89 | 69.19 → 69.19 | hindsight, 47 scan days 2026-11-09 to 2026-12-31 | |
| 2027-01-01 | 1 | dayoff.candidate_threshold 70 → 68 | 62.17 → 63.18 | 67.17 → 68.14 | deal 0.58, ladder 0.69, good 38%, closer look 15.9%, n 2329 | reverted: guardrail: trips sent for a closer look 15.9%, band 0.5% to 3.0% |
| 2027-01-01 | 2 | rolling_ladder.typical 55 → 50 | 62.17 → 60.72 | 67.17 → 66.25 | deal 0.53, ladder 0.69, good 38%, closer look 11.0%, n 2329 | reverted: not better by 1 |
| 2027-01-01 | 3 | rolling_window_days 60 → 90 | 62.17 → 62.17 | 67.17 → 67.17 | deal 0.56, ladder 0.69, good 38%, closer look 13.1%, n 2329 | reverted: changes no decision up to its bound |
| 2027-01-01 | 4 | weekend.candidate_threshold 70 → 68 | 62.17 → 62.56 | 67.17 → 67.81 | deal 0.56, ladder 0.69, good 38%, closer look 13.4%, n 2329 | reverted: guardrail: trips sent for a closer look 13.4%, band 0.5% to 3.0% |
| 2027-01-01 | 5 | price_curve.share_1 0.85 → 0.80 | 62.17 → 58.93 | 67.17 → 65.98 | deal 0.49, ladder 0.69, good 38%, closer look 8.9%, n 2329 | reverted: not better by 1 |
| 2027-01-01 | 6 | price_curve.share_2 1.00 → 0.95 | 62.17 → 62.17 | 67.17 → 67.17 | deal 0.56, ladder 0.69, good 38%, closer look 13.1%, n 2329 | reverted: changes no decision up to its bound |
| 2027-01-01 | 7 | rolling_ladder.good 35 → 30 | 62.17 → 62.55 | 67.17 → 67.59 | deal 0.56, ladder 0.69, good 34%, closer look 12.7%, n 2329 | reverted: not better by 1 |
| 2027-01-01 | 8 | price_curve.share_0 0.70 → 0.65 | 62.17 → 59.17 | 67.17 → 64.84 | deal 0.50, ladder 0.69, good 38%, closer look 10.0%, n 2329 | reverted: not better by 1 |
| 2027-01-01 | 9 | price_curve.share_2 1.00 → 1.05 | 62.17 → 62.17 | 67.17 → 67.17 | deal 0.56, ladder 0.69, good 38%, closer look 13.1%, n 2329 | reverted: changes no decision up to its bound |
| 2027-01-01 | 10 | dayoff.candidate_threshold 70 → 72 | 62.17 → 61.18 | 67.17 → 66.04 | deal 0.54, ladder 0.69, good 38%, closer look 11.0%, n 2329 | reverted: not better by 1 |
| 2027-01-01 | 11 | weekend.candidate_threshold 70 → 72 | 62.17 → 62.10 | 67.17 → 67.17 | deal 0.56, ladder 0.69, good 38%, closer look 13.1%, n 2329 | reverted: not better by 1 |
| 2027-01-01 | 12 | rolling_ladder.typical 55 → 60 | 62.17 → 63.53 | 67.17 → 69.07 | deal 0.58, ladder 0.69, good 38%, closer look 15.7%, n 2329 | reverted: guardrail: trips sent for a closer look 15.7%, band 0.5% to 3.0% |
| 2027-01-01 | 13 | rolling_window_days 60 → 45 | 62.17 → 62.22 | 67.17 → 67.52 | deal 0.56, ladder 0.69, good 38%, closer look 13.1%, n 2329 | reverted: not better by 1 |
| 2027-01-01 | night | 13 trials, 0 kept: no change | 62.17 → 62.17 | 67.17 → 67.17 | hindsight, 48 scan days 2026-11-09 to 2027-01-01 | |
| 2027-01-02 | 1 | dayoff.candidate_threshold 70 → 72 | 62.17 → 61.18 | 67.17 → 66.04 | deal 0.54, ladder 0.69, good 38%, closer look 11.0%, n 2329 | reverted: not better by 1 |
| 2027-01-02 | 2 | rolling_ladder.typical 55 → 60 | 62.17 → 63.53 | 67.17 → 69.07 | deal 0.58, ladder 0.69, good 38%, closer look 15.7%, n 2329 | reverted: guardrail: trips sent for a closer look 15.7%, band 0.5% to 3.0% |
| 2027-01-02 | 3 | price_curve.share_0 0.70 → 0.65 | 62.17 → 59.17 | 67.17 → 64.84 | deal 0.50, ladder 0.69, good 38%, closer look 10.0%, n 2329 | reverted: not better by 1 |
| 2027-01-02 | 4 | weekend.candidate_threshold 70 → 72 | 62.17 → 62.10 | 67.17 → 67.17 | deal 0.56, ladder 0.69, good 38%, closer look 13.1%, n 2329 | reverted: not better by 1 |
| 2027-01-02 | 5 | price_curve.share_1 0.85 → 0.80 | 62.17 → 58.93 | 67.17 → 65.98 | deal 0.49, ladder 0.69, good 38%, closer look 8.9%, n 2329 | reverted: not better by 1 |
| 2027-01-02 | 6 | price_curve.share_2 1.00 → 0.95 | 62.17 → 62.17 | 67.17 → 67.17 | deal 0.56, ladder 0.69, good 38%, closer look 13.1%, n 2329 | reverted: changes no decision up to its bound |
| 2027-01-02 | 7 | rolling_ladder.good 35 → 30 | 62.17 → 62.55 | 67.17 → 67.59 | deal 0.56, ladder 0.69, good 34%, closer look 12.7%, n 2329 | reverted: not better by 1 |
| 2027-01-02 | 8 | rolling_window_days 60 → 90 | 62.17 → 62.17 | 67.17 → 67.17 | deal 0.56, ladder 0.69, good 38%, closer look 13.1%, n 2329 | reverted: changes no decision up to its bound |
| 2027-01-02 | 9 | dayoff.candidate_threshold 70 → 68 | 62.17 → 63.18 | 67.17 → 68.14 | deal 0.58, ladder 0.69, good 38%, closer look 15.9%, n 2329 | reverted: guardrail: trips sent for a closer look 15.9%, band 0.5% to 3.0% |
| 2027-01-02 | 10 | weekend.candidate_threshold 70 → 68 | 62.17 → 62.56 | 67.17 → 67.81 | deal 0.56, ladder 0.69, good 38%, closer look 13.4%, n 2329 | reverted: guardrail: trips sent for a closer look 13.4%, band 0.5% to 3.0% |
| 2027-01-02 | 11 | rolling_ladder.typical 55 → 50 | 62.17 → 60.72 | 67.17 → 66.25 | deal 0.53, ladder 0.69, good 38%, closer look 11.0%, n 2329 | reverted: not better by 1 |
| 2027-01-02 | 12 | price_curve.share_2 1.00 → 1.05 | 62.17 → 62.17 | 67.17 → 67.17 | deal 0.56, ladder 0.69, good 38%, closer look 13.1%, n 2329 | reverted: changes no decision up to its bound |
| 2027-01-02 | 13 | rolling_window_days 60 → 45 | 62.17 → 62.22 | 67.17 → 67.52 | deal 0.56, ladder 0.69, good 38%, closer look 13.1%, n 2329 | reverted: not better by 1 |
| 2027-01-02 | night | 13 trials, 0 kept: no change | 62.17 → 62.17 | 67.17 → 67.17 | hindsight, 48 scan days 2026-11-09 to 2027-01-01 | |
