from django.core.management.base import BaseCommand
from store.models import User, Product, Log
from store.services.product_service import create_product, list_products
from store.services.cart_service import add_to_cart, view_cart
from store.services.order_service import checkout_cart
from store.engines.failure_engine import toggle_payment_failure, is_failure_enabled
import threading

class Command(BaseCommand):
    help = 'Run E-commerce backend simulation CLI'

    def handle(self, *args, **kwargs):
        self.stdout.write(self.style.SUCCESS("Welcome to E-Commerce Simulation CLI\n"))
        self.seed_data()
        
        while True:
            self.show_menu()
            choice = input("\nSelect an option: ")
            
            try:
                if choice == '1':
                    self.add_product()
                elif choice == '2':
                    self.view_products()
                elif choice == '3':
                    self.add_to_cart()
                elif choice == '4':
                    self.view_cart()
                elif choice == '5':
                    self.create_order()
                elif choice == '6':
                    self.toggle_failure()
                elif choice == '7':
                    self.view_logs()
                elif choice == '8':
                    self.simulate_concurrency()
                elif choice == '0':
                    self.stdout.write("Exiting...")
                    break
                else:
                    self.stdout.write(self.style.ERROR("Invalid choice."))
            except Exception as e:
                self.stdout.write(self.style.ERROR(f"Error: {str(e)}"))

    def seed_data(self):
        if not User.objects.exists():
            User.objects.create(username="test_user")
            User.objects.create(username="concurrent_user_1")
            User.objects.create(username="concurrent_user_2")
            
        if not Product.objects.exists():
            create_product("Laptop", 1200.00, 10)
            create_product("Mouse", 25.00, 50)
            create_product("Keyboard", 75.00, 30)
            self.stdout.write(self.style.SUCCESS("Seed data initialized.\n"))
            
    def get_main_user(self):
        return User.objects.get(username="test_user")

    def show_menu(self):
        menu = """
      --- MAIN MENU ---
      1. Add product
      2. View products
      3. Add to cart
      4. View cart
      5. Create order
      6. Toggle payment failure (Currently: {})
      7. View logs
      8. Simulate concurrent orders
      0. Exit
        """.format("ON" if is_failure_enabled() else "OFF")
        print(menu)

    def add_product(self):
        name = input("Product name: ")
        price = float(input("Price: "))
        stock = int(input("Stock: "))
        create_product(name, price, stock)
        self.stdout.write(self.style.SUCCESS(f"Added product: {name}"))

    def view_products(self):
        products = list_products()
        if not products:
            print("No products available.")
        for p in products:
            print(f"[{p.id}] {p.name} - ${p.price} ({p.stock} in stock)")

    def add_to_cart(self):
        self.view_products()
        pid = input("Enter Product ID to add: ")
        qty = int(input("Quantity: "))
        user = self.get_main_user()
        add_to_cart(user, pid, qty)
        self.stdout.write(self.style.SUCCESS("Added to cart."))

    def view_cart(self):
        user = self.get_main_user()
        items = view_cart(user)
        if not items:
            print("Cart is empty.")
            return
        for item in items:
            print(f"- {item.quantity} x {item.product.name} @ ${item.product.price}")

    def create_order(self):
        user = self.get_main_user()
        try:
            order = checkout_cart(user)
            self.stdout.write(self.style.SUCCESS(f"Checkout complete. Order Status: {order.status}"))
        except Exception as e:
            self.stdout.write(self.style.ERROR(f"Checkout failed: {e}"))

    def toggle_failure(self):
        state = toggle_payment_failure()
        self.stdout.write(self.style.WARNING(f"Payment Failure is now {'ON' if state else 'OFF'}"))

    def view_logs(self):
        logs = Log.objects.order_by('-timestamp')[:20]
        if not logs:
            print("No logs available yet.")
        for log in logs:
            print(log)

    def simulate_concurrency(self):
        p = create_product("Limited Edition Item", 500.00, 1)
        u1 = User.objects.get(username="concurrent_user_1")
        u2 = User.objects.get(username="concurrent_user_2")
        
        add_to_cart(u1, p.id, 1)
        add_to_cart(u2, p.id, 1)
        
        self.stdout.write(self.style.WARNING(f"Created Product '{p.name}' with 1 stock."))
        self.stdout.write(self.style.WARNING("Both users have 1 item in cart. Proceeding to checkout simultaneously..."))
        
        def run_checkout(user):
            try:
                checkout_cart(user)
                print(f"\n[Thread for {user.username}] Checkout Succeeded!")
            except Exception as e:
                print(f"\n[Thread for {user.username}] Checkout Failed: {e}")
                
        t1 = threading.Thread(target=run_checkout, args=(u1,))
        t2 = threading.Thread(target=run_checkout, args=(u2,))
        
        t1.start()
        t2.start()
        
        t1.join()
        t2.join()
        
        p.refresh_from_db()
        self.stdout.write(self.style.SUCCESS(f"\nSimulation ended. Final Stock: {p.stock}"))
