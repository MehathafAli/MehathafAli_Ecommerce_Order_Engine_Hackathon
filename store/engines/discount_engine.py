from decimal import Decimal

def calculate_discount(total_amount, total_quantity):
    """
    Apply rules:
    - Total > 1000 -> 10% discount
    - Quantity > 3 -> extra discount (5%)
    """
    discount_percentage = Decimal('0.0')
    if total_amount > Decimal('1000.00'):
        discount_percentage += Decimal('10.0')
    if total_quantity > 3:
        discount_percentage += Decimal('5.0')
        
    discount = (total_amount * discount_percentage) / Decimal('100.0')
    return discount
