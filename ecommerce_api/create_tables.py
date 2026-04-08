# create_tables.py
from core.database import engine, Base
from models.order_models import Product, Order, OrderItem
from models.user_models import User
from models.cart_models import Cart, CartItem

print("Creating database tables in PostgreSQL...")

# This command looks at all the models that inherited from 'Base'
# and translates them into SQL 'CREATE TABLE' commands.
Base.metadata.create_all(bind=engine)

print("Tables created successfully!")
