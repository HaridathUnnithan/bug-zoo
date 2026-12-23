from decimal import Decimal

import pytest

from shop.cart import Cart


@pytest.fixture
def cart():
    cart = Cart()
    cart.add("Notebook", "100.00", 2)
    cart.add("Pen", "20.00")
    return cart


def test_subtotal_counts_quantities(cart):
    assert cart.subtotal() == Decimal("220.00")


def test_adding_the_same_item_increases_quantity(cart):
    cart.add("Pen", "20.00", 2)
    assert [item.quantity for item in cart.items] == [2, 3]


def test_remove_takes_the_item_out(cart):
    cart.remove("Notebook")
    assert [item.name for item in cart.items] == ["Pen"]
    assert cart.subtotal() == Decimal("20.00")


def test_quantity_must_be_positive(cart):
    with pytest.raises(ValueError):
        cart.add("Eraser", "5.00", 0)


def test_total_includes_gst(cart):
    assert cart.total() == Decimal("259.60")


def test_summary(cart):
    assert cart.summary() == {
        "item_count": 3,
        "subtotal": Decimal("220.00"),
        "average_item_price": Decimal("73.33"),
        "total": Decimal("259.60"),
    }


@pytest.mark.parametrize(
    ("prices", "expected"),
    [
        (["10.03", "10.03", "10.03"], "35.52"),
        (["4.99", "7.49", "2.49", "9.99"], "29.46"),
        (["1.03", "1.03", "1.03", "1.03"], "4.88"),
    ],
)
def test_order_page_total(prices, expected):
    cart = Cart()
    for number, price in enumerate(prices):
        cart.add(f"Item {number}", price)
    assert cart.total() == Decimal(expected)
