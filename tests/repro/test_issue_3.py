from datetime import datetime, timezone
from decimal import Decimal
import pytest
from shop.cart import Cart
from shop.invoices import build_invoice

def test_invoice_customer_name_non_ascii():
    cart = Cart()
    cart.add("Notebook", "100.00")
    placed_at = datetime(2026, 12, 10, 9, 30, tzinfo=timezone.utc)
    invoice = build_invoice("INV-002", "ഹരിദാസ്", cart, placed_at)
    assert invoice["customer"] == "ഹരിദാസ്"
    assert "ഹരിദാസ്" in invoice["greeting"]
