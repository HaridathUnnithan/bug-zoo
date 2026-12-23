from decimal import Decimal

import pytest

from shop.cart import Cart
from shop.discounts import coupon_value, total_discount


@pytest.fixture
def cart():
    cart = Cart()
    cart.add("Backpack", "1000.00")
    return cart


def test_percent_coupon():
    assert coupon_value("SAVE10", Decimal("250.00")) == Decimal("25.00")


def test_flat_coupon():
    assert coupon_value("FLAT50", Decimal("250.00")) == Decimal("50")


def test_coupon_lowers_the_total(cart):
    assert cart.apply_coupon("SAVE10") is True
    assert cart.discount() == Decimal("100.00")
    assert cart.total() == Decimal("1080.00")


def test_coupon_codes_ignore_case_and_spaces(cart):
    assert cart.apply_coupon(" save10 ") is True
    assert cart.discount() == Decimal("100.00")


def test_unknown_coupon_is_refused(cart):
    assert cart.apply_coupon("NOPE") is False
    assert cart.discount() == Decimal("0")


def test_two_different_coupons_can_be_combined(cart):
    assert cart.apply_coupon("SAVE10") is True
    assert cart.apply_coupon("FLAT50") is True
    assert cart.discount() == Decimal("150.00")


def test_discount_is_never_more_than_the_subtotal():
    assert total_discount(["FLAT50"], Decimal("30.00")) == Decimal("30.00")
