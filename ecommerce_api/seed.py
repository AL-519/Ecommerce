# seed.py
from core.database import engine, Base, SessionLocal
from models.user_models import User
from models.order_models import Product, Order, OrderItem
from models.cart_models import Cart, CartItem


def initialize_database():
    print("🚀 Connecting to Neon and creating tables...")
    # This looks at all your models and builds the tables in Postgres!
    Base.metadata.create_all(bind=engine)
    print("✅ Tables created successfully.")


def seed_products():
    db = SessionLocal()
    try:
        # Check if the catalog is already populated
        if db.query(Product).count() > 0:
            print("📦 Products already exist in the database. Skipping seed.")
            return

        print("🌱 Seeding initial products...")
        initial_products = [
            Product(name="Mechanical Keyboard Pro",
                    price=129.99, inventory_count=50),
            Product(name="Wireless Gaming Mouse",
                    price=79.99, inventory_count=120),
            Product(name="27-inch 4K IPS Monitor",
                    price=349.50, inventory_count=30),
            Product(name="Noise Cancelling Studio Headphones",
                    price=199.00, inventory_count=75),
            Product(name="100W USB-C Fast Charger",
                    price=34.99, inventory_count=200),
            Product(name="Ergonomic Desk Chair",
                    price=249.00, inventory_count=15)
        ]

        db.add_all(initial_products)
        db.commit()
        print("✅ Storefront populated with starting inventory!")

    except Exception as e:
        print(f"❌ Error seeding data: {e}")
        db.rollback()
    finally:
        db.close()


if __name__ == "__main__":
    print("Starting database initialization sequence...")
    initialize_database()
    seed_products()
    print("🎉 All done! You can now start the server.")
