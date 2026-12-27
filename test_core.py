from core import get_ddd, get_percents, get_service_day
from datetime import datetime
import pytest


def test_get_ddd():
    dmb_date = datetime(2027, 11, 12, 6, 0)
    now = datetime(2027, 11, 11, 6, 0)

    result = get_ddd(dmb_date, now)

    assert result == (1, 0, 0, 0)


def test_get_ddd_with_hours():
    dmb_date = datetime(2027, 11, 11, 6, 0, 0)
    now = datetime(2027, 11, 9, 3, 44, 40)

    result = get_ddd(dmb_date, now)

    assert result == (2, 2, 15, 20)


def test_get_percents():
    start_day = datetime(2027, 1, 1, 6, 0, 0)
    dmb_date = datetime(2027, 1, 11, 6, 0, 0)
    now = datetime(2027, 1, 6, 6, 0, 0)

    result = get_percents(start_day, dmb_date, now)

    assert result == 50.0


def test_get_percents_start():
    start_day = datetime(2027, 1, 1, 6, 0, 0)
    dmb_date = datetime(2027, 1, 11, 6, 0, 0)
    now = datetime(2027, 1, 1, 6, 0, 0)

    result = get_percents(start_day, dmb_date, now)

    assert result == 0.0


def test_get_percents_end():
    start_day = datetime(2027, 1, 1, 6, 0, 0)
    dmb_date = datetime(2027, 1, 11, 6, 0, 0)
    now = datetime(2027, 1, 11, 6, 0, 0)

    result = get_percents(start_day, dmb_date, now)

    assert result == 100.0
    

def test_get_service_day():
    start_day = datetime(2027, 1, 1, 6, 0, 0)
    now = datetime(2027, 1, 6, 6, 0, 0)

    result = get_service_day(start_day, now)

    assert result == 6


def test_get_percents_zero_division():
    start_day = datetime(2027, 1, 1, 6, 0, 0)
    dmb_date = datetime(2027, 1, 1, 6, 0, 0)
    now = datetime(2027, 1, 1, 6, 0, 0)

    with pytest.raises(ValueError):
        get_percents(start_day, dmb_date, now)
        