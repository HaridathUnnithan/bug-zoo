"""Coupon codes and what they are worth."""

from decimal import Decimal

from shop.money import to_money

PERCENT_COUPONS = {
    "SAVE10": Decimal("10"),
    "FESTIVE20": Decimal("20"),
}

FLAT_COUPONS = {
    "FLAT50": Decimal("50"),
}


def normalize_code(code):
    """Coupon codes are not case sensitive and may be typed with spaces around them."""
    return code.strip().upper()


def is_known_coupon(code):
    return code in PERCENT_COUPONS or code in FLAT_COUPONS


def coupon_value(code, subtotal):
    """Return how many rupees a coupon takes off the given subtotal."""
    if code in PERCENT_COUPONS:
        return to_money(subtotal * PERCENT_COUPONS[code] / 100)
    return FLAT_COUPONS[code]


def total_discount(codes, subtotal):
    """Return the combined value of the coupons, never more than the subtotal."""
    value = sum((coupon_value(code, subtotal) for code in codes), Decimal("0"))
    return min(to_money(value), subtotal)
