from decimal import Decimal
import pytest
from shop.vouchers import is_valid_token, new_voucher_token

def test_diwali_campaign_gift_vouchers_are_valid():
    # Campaign name with lowercase or mixed case / new tokens generated for Diwali campaign
    token = new_voucher_token("Diwali")
    assert is_valid_token(token) is True
