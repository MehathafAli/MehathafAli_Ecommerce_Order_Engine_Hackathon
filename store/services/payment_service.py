from store.engines.failure_engine import simulate_payment_outcome

def process_payment(order, amount):
    """Simulates payment gateway."""
    return simulate_payment_outcome()
