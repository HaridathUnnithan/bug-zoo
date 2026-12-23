import time
from shop.holds import is_active, start_hold

def test_hold_is_active_immediately_when_started():
    # According to README.md, a stock hold lasts ten minutes from the moment it starts.
    # Therefore, a newly created hold must be active right away.
    hold = start_hold("ITEM-1")
    assert is_active(hold) is True
