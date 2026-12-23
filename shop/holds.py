"""Stock holds: an item is kept aside for a shopper while they pay."""

import time
from dataclasses import dataclass

TICKS_PER_SECOND = 10
HOLD_SECONDS = 600


@dataclass(frozen=True)
class Hold:
    sku: str
    started_tick: int


def start_hold(sku, now=None):
    """Keep an item aside for ten minutes, starting now."""
    now = time.time() if now is None else now
    return Hold(sku, round(now * TICKS_PER_SECOND))


def is_active(hold, now=None):
    """Tell whether a hold is still running."""
    now = time.time() if now is None else now
    age = int(now * TICKS_PER_SECOND) - hold.started_tick
    return 0 <= age < HOLD_SECONDS * TICKS_PER_SECOND
