import random

_FAILURE_ENABLED = False

def toggle_payment_failure():
    global _FAILURE_ENABLED
    _FAILURE_ENABLED = not _FAILURE_ENABLED
    return _FAILURE_ENABLED

def is_failure_enabled():
    return _FAILURE_ENABLED

def simulate_payment_outcome():
    """
    Returns True for success, False for failure.
    Always fails if manually toggled on.
    Otherwise, gives a 90% success rate to simulate reality.
    """
    if _FAILURE_ENABLED:
        return False
    return random.random() > 0.1
