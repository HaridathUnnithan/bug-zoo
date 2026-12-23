"""Customer names."""


def clean_name(raw):
    """Tidy up a name typed by a customer: trim it and collapse repeated spaces."""
    name = " ".join(raw.split())
    return name.encode("ascii", "ignore").decode("ascii")


def greeting(raw):
    """The opening line of an email or invoice."""
    return f"Dear {clean_name(raw) or 'Customer'},"
