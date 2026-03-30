from django.shortcuts import render, redirect
from django.contrib import messages
from django.http import HttpResponse

from store.models import User, Product, Log, Cart
from store.services.product_service import list_products
from store.services.cart_service import add_to_cart, view_cart, get_or_create_cart
from store.services.order_service import checkout_cart, FraudDetectedError
from store.engines.failure_engine import toggle_payment_failure, is_failure_enabled
import threading

def get_session_user():
    # Helper to mock logged-in state without complex auth
    user, _ = User.objects.get_or_create(username="test_user")
    return user

def product_list(request):
    products = list_products()
    failure_mode = is_failure_enabled()
    return render(request, 'store/index.html', {
        'products': products,
        'failure_mode': failure_mode
    })

def cart_view(request):
    user = get_session_user()
    items = view_cart(user)
    total = sum(item.product.price * item.quantity for item in items)
    return render(request, 'store/cart.html', {'items': items, 'total': total})

def add_to_cart_view(request, product_id):
    if request.method == 'POST':
        user = get_session_user()
        qty = int(request.POST.get('quantity', 1))
        add_to_cart(user, product_id, qty)
        messages.success(request, "Item added to cart")
        return redirect('product_list')
    return redirect('product_list')

def checkout_view(request):
    user = get_session_user()
    if request.method == 'POST':
        try:
            order = checkout_cart(user)
            if order.status == 'PAID':
                messages.success(request, f"Order #{order.id} paid successfully.")
            else:
                messages.error(request, f"Payment failed for Order #{order.id}.")
        except FraudDetectedError as e:
            messages.error(request, f"Fraud Alert: {e}")
        except Exception as e:
            messages.error(request, f"Checkout Error: {e}")
            
        return redirect('cart_view')
    return redirect('cart_view')

def logs_view(request):
    logs = Log.objects.order_by('-timestamp')[:50]
    return render(request, 'store/logs.html', {'logs': logs})

def toggle_failure_view(request):
    if request.method == 'POST':
        state = toggle_payment_failure()
        if state:
            messages.warning(request, "Payment failures are now GUARANTEED (ON)")
        else:
            messages.success(request, "Payment failures are OFF (Natural Randomization Enabled)")
    return redirect('product_list')

def simulate_concurrency_view(request):
    if request.method == 'POST':
        from store.services.product_service import create_product
        p = create_product("Limited Edition Item", 500.00, 1)
        
        u1, _ = User.objects.get_or_create(username="concurrent_user_1")
        u2, _ = User.objects.get_or_create(username="concurrent_user_2")
        
        add_to_cart(u1, p.id, 1)
        add_to_cart(u2, p.id, 1)
        
        def run_checkout(user):
            try:
                checkout_cart(user)
            except Exception:
                pass
                
        t1 = threading.Thread(target=run_checkout, args=(u1,))
        t2 = threading.Thread(target=run_checkout, args=(u2,))
        t1.start()
        t2.start()
        t1.join()
        t2.join()
        
        p.refresh_from_db()
        messages.info(request, f"Concurrency simulation executed. Final stock for '{p.name}': {p.stock}")
    return redirect('logs')
