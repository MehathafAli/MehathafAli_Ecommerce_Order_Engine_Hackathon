from store.models import Log
from store.core.event_bus import order_created, payment_success, payment_failed
from django.dispatch import receiver

@receiver(order_created)
def log_order_created(sender, **kwargs):
    order = kwargs.get('order')
    Log.objects.create(
        event_type="ORDER_CREATED",
        message=f"Order #{order.id} was created for {order.user.username} with amount ${order.total_amount}"
    )

@receiver(payment_success)
def log_payment_success(sender, **kwargs):
    order = kwargs.get('order')
    Log.objects.create(
        event_type="PAYMENT_SUCCESS",
        message=f"Payment SUCCESS for Order #{order.id}"
    )

@receiver(payment_failed)
def log_payment_failed(sender, **kwargs):
    order = kwargs.get('order')
    msg = kwargs.get('message', 'Payment failed.')
    Log.objects.create(
        event_type="PAYMENT_FAILED",
        message=f"Payment FAILED for Order #{order.id}: {msg}"
    )
