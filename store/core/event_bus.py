import django.dispatch

order_created = django.dispatch.Signal()
payment_success = django.dispatch.Signal()
payment_failed = django.dispatch.Signal()
