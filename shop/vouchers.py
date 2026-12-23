"""Gift vouchers."""

import re
import secrets

TOKEN_ALPHABET = "ABCDEFGHJKLMNPQRSTUVWXYZ23456789"
TOKEN_PATTERN = re.compile(r"[A-Z]+-[A-Z2-9]{8}")


def new_voucher_token(campaign):
    """Create a token for a gift voucher, for example 'DIWALI-7KQ2M9XA'."""
    try:
        prefix = campaign.strip().upper()
    except AttributeError:
        prefix = "GIFT"
    return prefix + "-" + "".join(secrets.choice(TOKEN_ALPHABET) for _ in range(8))


def is_valid_token(token):
    """Check a voucher token typed at checkout."""
    return TOKEN_PATTERN.fullmatch(token.strip().upper()) is not None
