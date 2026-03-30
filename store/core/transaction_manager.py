from django.db import transaction

def execute_in_transaction(func):
    """
    Decorator to run operations in a database transaction block.
    """
    def wrapper(*args, **kwargs):
        with transaction.atomic():
            return func(*args, **kwargs)
    return wrapper
