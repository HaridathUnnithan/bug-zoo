from datetime import date, datetime, timezone

from shop.dates import format_timestamp, order_date, return_deadline

AFTERNOON = datetime(2026, 12, 10, 9, 30, tzinfo=timezone.utc)


def test_format_timestamp_uses_indian_time():
    assert format_timestamp(AFTERNOON) == "10 Dec 2026, 03:00 PM IST"


def test_order_date():
    assert order_date(AFTERNOON) == date(2026, 12, 10)


def test_return_deadline_is_seven_days_later():
    assert return_deadline(AFTERNOON) == date(2026, 12, 17)
