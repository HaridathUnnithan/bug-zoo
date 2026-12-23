"""Money helpers. All amounts are Decimal rupees."""

from decimal import ROUND_HALF_UP, Decimal

GST_RATE = Decimal("0.18")
PAISE = Decimal("0.01")


def to_money(value):
    """Convert a number or text to rupees, rounded to the nearest paisa."""
    return Decimal(str(value)).quantize(PAISE, rounding=ROUND_HALF_UP)


def format_money(amount):
    """Format an amount for display, for example 'Rs 1,250.00'."""
    return f"Rs {to_money(amount):,.2f}"
