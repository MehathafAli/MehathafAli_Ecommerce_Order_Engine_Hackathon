# 🛒 E-Commerce Backend Simulation CLI (Django)

A modular **Django-based backend simulation** of a real-world e-commerce system.
This project demonstrates **transactions, concurrency control, event-driven architecture, and failure handling** using a CLI interface.

---

## 🚀 Features

* ✅ Modular architecture (Core / Services / Engines)
* 🔄 Transaction management with rollback (`transaction.atomic`)
* 🔐 Concurrency control using `select_for_update`
* 📡 Event-driven system using Django Signals
* 🧠 Fraud detection (rate limiting orders)
* 💸 Discount engine (rule-based pricing)
* 💳 Payment simulation with failure injection
* 📦 Inventory reservation & release system
* 🧾 Logging system (audit trail)
* 🖥️ Interactive CLI (menu-driven)
* ⚡ Concurrent order simulation using threading

---

## 📂 Project Structure

```
ecommerce_sim/
│
├── core/
│   ├── event_bus.py
│   ├── lock_manager.py
│   ├── transaction_manager.py
│
├── services/
│   ├── product_service.py
│   ├── inventory_service.py
│   ├── cart_service.py
│   ├── order_service.py
│   ├── payment_service.py
│   ├── logging_service.py
│
├── engines/
│   ├── discount_engine.py
│   ├── fraud_engine.py
│   ├── failure_engine.py
│
├── store/
│   ├── models.py
│   ├── management/
│   │   └── commands/
│   │       └── run_simulation.py
│
├── manage.py
└── db.sqlite3
```

---

## ⚙️ Installation & Setup

### 1️⃣ Clone Repository

```bash
git clone https://github.com/your-username/ecommerce-sim.git
cd ecommerce-sim
```

---

### 2️⃣ Create Virtual Environment

```bash
python -m venv venv
source venv/bin/activate   # Linux / Mac
venv\Scripts\activate      # Windows
```

---

### 3️⃣ Install Dependencies

```bash
pip install django
```

---

### 4️⃣ Run Migrations

```bash
python manage.py makemigrations
python manage.py migrate
```

---

### 5️⃣ Run CLI Simulation

```bash
python manage.py run_simulation
```

---

## 🧪 CLI Options

When you run the CLI, you’ll see:

```
1. Add Product
2. View Products
3. Add to Cart
4. View Cart
5. Create Order
6. Toggle Payment Failure
7. View Logs
8. Simulate Concurrent Orders
```

---

## 🔄 Core Concepts Implemented

### 🧾 Transactions

* Ensures all steps succeed or rollback completely

### 🔐 Concurrency Control

* Prevents overselling using row-level locking

### 📡 Event System

* Signals trigger logging and system reactions

### ⚠️ Failure Handling

* Payment failures trigger rollback automatically

---

## ⚡ Example Flow

1. Add product with stock
2. Add product to cart
3. Create order
4. System will:

   * Check fraud rules
   * Apply discounts
   * Reserve inventory
   * Process payment
   * Commit or rollback

---

## 🧠 Simulation Features

### 💥 Failure Injection

Simulate payment failures to test rollback system.

### 🧵 Concurrency Testing

Simulate multiple users placing orders at the same time.

---

## 📌 Notes

* Uses **SQLite** (sufficient for simulation)
* For real-world scaling, use **PostgreSQL**
* Threading is used for concurrency simulation (not production-grade)

---

## 🛠️ Future Improvements

* REST API with Django REST Framework
* JWT Authentication
* Real payment gateway integration
* Redis-based locking system
* Docker support

---

## 🤝 Contributing

Feel free to fork and improve the project 🚀

---

## 📄 License

This project is for educational purposes.

---

## 👨‍💻 Author

Built with ❤️ using Django
