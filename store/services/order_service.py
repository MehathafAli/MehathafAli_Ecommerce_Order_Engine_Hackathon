from decimal import Decimal
from store.core.transaction_manager import execute_in_transaction
from store.models import Order, OrderItem, Cart
from store.services.inventory_service import reserve_stock, release_stock, OutOfStockError
from store.services.payment_service import process_payment
from store.engines.discount_engine import calculate_discount
from store.engines.fraud_engine import check_fraud
from store.core.event_bus import order_created, payment_success, payment_failed

class FraudDetectedError(Exception):
    pass

@execute_in_transaction
def checkout_cart(user):
    """
    Convert cart to order.
    Calls inventory + discount + payment.
    Wrapped in transaction.atomic by decorator.
    """
    if check_fraud(user):
        raise FraudDetectedError("Fraud engine blocked this transaction: Too many requests.")
        
    try:
        cart = Cart.objects.get(user=user)
    except Cart.DoesNotExist:
        raise ValueError("Cart is empty.")
        
    cart_items = cart.items.all()
    if not cart_items:
        raise ValueError("Cart is empty.")
        
    total_amount = Decimal('0.00')
    total_qty = 0
    reserved_items = []
    
    # 1. Reserve Stock
    # Throws OutOfStockError on failure -> aborts atomic transaction automatically.
    for item in cart_items:
        reserve_stock(item.product.id, item.quantity)
        reserved_items.append(item)
        total_amount += (item.product.price * item.quantity)
        total_qty += item.quantity
        
    # 2. Apply Discounts
    discount = calculate_discount(total_amount, total_qty)
    final_amount = total_amount - discount
    
    # 3. Create Order
    order = Order.objects.create(user=user, total_amount=final_amount, status='PENDING')
    
    for item in cart_items:
        OrderItem.objects.create(
            order=order,
            product=item.product,
            quantity=item.quantity,
            price=item.product.price
        )
        
    # Trigger Order Created Event
    order_created.send(sender=Order, order=order)
    
    # 4. Process Payment
    if process_payment(order, final_amount):
        order.status = 'PAID'
        order.save()
        cart.items.all().delete()
        payment_success.send(sender=Order, order=order)
        return order
    else:
        # 5. Payment Failed Handling
        # We manually release stock so the Order explicitly survives the failure
        # as per "release stock on failure" instead of database rollback destroying log trace.
        for item in reserved_items:
            release_stock(item.product.id, item.quantity)
            
        order.status = 'FAILED'
        order.save()
        payment_failed.send(sender=Order, order=order, message="Declined by payment gateway.")
        return order
