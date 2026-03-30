from django.urls import path
from . import views

urlpatterns = [
    path('', views.product_list, name='product_list'),
    path('cart/', views.cart_view, name='cart_view'),
    path('add-to-cart/<int:product_id>/', views.add_to_cart_view, name='add_to_cart'),
    path('checkout/', views.checkout_view, name='checkout'),
    path('logs/', views.logs_view, name='logs'),
    path('toggle-failure/', views.toggle_failure_view, name='toggle_failure'),
    path('simulate-concurrency/', views.simulate_concurrency_view, name='simulate_concurrency'),
]
