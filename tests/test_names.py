from shop.names import clean_name, greeting


def test_clean_name_tidies_spaces():
    assert clean_name("  Hari   Das ") == "Hari Das"


def test_greeting():
    assert greeting("Lakshmi") == "Dear Lakshmi,"


def test_greeting_without_a_name():
    assert greeting("   ") == "Dear Customer,"
