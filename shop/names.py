"""Customer names."""


def clean_name(raw):
    """Tidy up a name typed by a customer: trim it and collapse repeated spaces."""
    return " ".join(raw.split())


def greeting(raw):
    """The opening line of an email or invoice."""
    return f"Dear {clean_name(raw) or 'Customer'},"
