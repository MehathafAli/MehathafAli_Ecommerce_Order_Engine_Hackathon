from django.utils import timezone
from datetime import timedelta
from store.models import Order

def check_fraud(user):
    """
    Block if more than 3 orders per minute.
    Returns True if fraudulent, False otherwise.
    """
    one_minute_ago = timezone.now() - timedelta(minutes=1)
    recent_orders_count = Order.objects.filter(
        user=user, 
        created_at__gte=one_minute_ago
    ).count()
    
    if recent_orders_count >= 3:
        return True
    return False
