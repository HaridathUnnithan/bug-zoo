"""Dates and times. Orders are stored in UTC, and the shop runs on Indian time."""

from datetime import timedelta, timezone

IST = timezone(timedelta(hours=5, minutes=30), "IST")
RETURN_WINDOW_DAYS = 7


def format_timestamp(moment):
    """Format a stored UTC time for the order history page."""
    return moment.astimezone(IST).strftime("%d %b %Y, %I:%M %p IST")


def order_date(placed_at):
    """Return the calendar date of an order, as printed on its invoice."""
    return placed_at.astimezone(IST).date()


def return_deadline(placed_at):
    """Return the last date on which an order can be sent back."""
    return order_date(placed_at) + timedelta(days=RETURN_WINDOW_DAYS)
