from datetime import date

from radar.autofix_drill import nights


def test_a_friday_to_monday_trip_has_three_nights():
    assert nights(date(2027, 1, 8), date(2027, 1, 11)) == 3


def test_a_same_day_trip_has_no_nights():
    assert nights(date(2027, 1, 8), date(2027, 1, 8)) == 0
