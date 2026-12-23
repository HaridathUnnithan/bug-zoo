from decimal import Decimal
import pytest
from shop.cart import Cart

def test_empty_cart_summary():
    cart = Cart()
    assert cart.summary() == {
        "item_count": 0,
        "subtotal": Decimal("0.00"),
        "average_item_price": Decimal("0.00"),
        "total": Decimal("0.00"),
    }
