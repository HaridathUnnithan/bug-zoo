import pytest

from shop.vouchers import is_valid_token, new_voucher_token


def test_token_starts_with_the_campaign():
    assert new_voucher_token(" diwali ").startswith("DIWALI-")


def test_token_without_a_campaign():
    assert new_voucher_token(None).startswith("GIFT-")


def test_well_formed_token_is_accepted():
    assert is_valid_token("DIWALI-7KQ2M9XA")
    assert is_valid_token(" diwali-7kq2m9xa ")


@pytest.mark.parametrize("token", ["", "DIWALI", "DIWALI-7KQ2M9", "DIWALI-7KQ2M9XA5"])
def test_malformed_token_is_refused(token):
    assert not is_valid_token(token)
