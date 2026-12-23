from datetime import datetime, timezone, date
from decimal import Decimal
import pytest
from shop.cart import Cart
from shop.invoices import build_invoice
from shop.dates import order_date, return_deadline

def test_invoice_date_and_return_deadline_after_midnight_ist():
    # 12:20 AM IST on 24 December 2026 is 18:50 UTC on 23 December 2026.
    placed_at = datetime(2026, 12, 23, 18, 50, tzinfo=timezone.utc)
    cart = Cart()
    cart.add("Item", "100.00")
    invoice = build_invoice("INV-006", "Test Customer", cart, placed_at)
    
    assert order_date(placed_at) == date(2026, 12, 24)
    assert invoice["date"] == date(2026, 12, 24)
    assert return_deadline(placed_at) == date(2026, 12, 31)
