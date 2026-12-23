from datetime import date, datetime, timezone
from decimal import Decimal

import pytest

from shop.cart import Cart
from shop.invoices import build_invoice, invoice_total, render_invoice

PLACED_AT = datetime(2026, 12, 10, 9, 30, tzinfo=timezone.utc)


@pytest.fixture
def invoice():
    cart = Cart()
    cart.add("Notebook", "100.00", 2)
    cart.apply_coupon("SAVE10")
    return build_invoice("INV-001", "Lakshmi", cart, PLACED_AT)


def test_build_invoice(invoice):
    assert invoice["customer"] == "Lakshmi"
    assert invoice["date"] == date(2026, 12, 10)
    assert invoice["lines"] == [("Notebook", 2, Decimal("200.00"))]
    assert invoice["total"] == Decimal("216.00")


def test_render_invoice(invoice):
    assert render_invoice(invoice).splitlines() == [
        "INVOICE INV-001",
        "Date: 2026-12-10",
        "",
        "Dear Lakshmi,",
        "",
        "2 x Notebook: Rs 200.00",
        "Discount: Rs 20.00",
        "Total (including GST): Rs 216.00",
    ]


@pytest.mark.parametrize(
    ("prices", "expected"),
    [
        (["10.03", "10.03", "10.03"], "35.51"),
        (["4.99", "7.49", "2.49", "9.99"], "29.45"),
        (["1.03", "1.03", "1.03", "1.03"], "4.86"),
    ],
)
def test_invoice_total(prices, expected):
    cart = Cart()
    for number, price in enumerate(prices):
        cart.add(f"Item {number}", price)
    assert invoice_total(cart) == Decimal(expected)
