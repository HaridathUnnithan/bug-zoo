from shop.holds import is_active, start_hold

START = 1_800_000_000.0


def test_hold_is_active_while_the_shopper_pays():
    hold = start_hold("BAG-01", now=START)
    assert is_active(hold, now=START + 300)


def test_hold_ends_after_ten_minutes():
    hold = start_hold("BAG-01", now=START)
    assert not is_active(hold, now=START + 601)


def test_hold_remembers_the_item():
    assert start_hold("BAG-01", now=START).sku == "BAG-01"
