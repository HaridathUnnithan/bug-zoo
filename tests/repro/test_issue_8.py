from decimal import Decimal
import pytest
from shop.cart import Cart

def test_coupon_applied_multiple_times_does_not_stack_indefinitely():
    cart = Cart()
    cart.add("Backpack", "1000.00")
    
    # Apply SAVE10 once
    assert cart.apply_coupon("SAVE10") is True
    assert cart.discount() == Decimal("100.00")
    
    # Applying SAVE10 again should be refused or not stack further
    assert cart.apply_coupon("SAVE10") is False
    assert cart.discount() == Decimal("100.00")
    assert cart.total() == Decimal("1080.00")
