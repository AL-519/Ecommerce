# api/admin.py
from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from core.dependencies import get_db, require_admin
from models.order_models import Product, OrderItem, Order
from models.user_models import User

router = APIRouter(prefix="/admin", tags=["Admin"])


@router.get("/analytics")
def get_store_analytics(db: Session = Depends(get_db), admin_user: User = Depends(require_admin)):
    """Returns total revenue and a list of buyers for every product."""
    products = db.query(Product).all()
    analytics = []

    for product in products:
        # Find every time this product was ordered
        order_items = db.query(OrderItem).filter(
            OrderItem.product_id == product.id).all()

        total_earned = 0.0
        buyers = set()  # We use a Set to automatically prevent duplicate emails

        for item in order_items:
            # Calculate revenue for this specific item batch
            total_earned += (item.quantity * product.price)

            # Find the original order to get the customer's email
            order = db.query(Order).filter(Order.id == item.order_id).first()
            if order:
                buyers.add(order.customer_email)

        analytics.append({
            "product_id": product.id,
            "product_name": product.name,
            "total_earned": total_earned,
            "buyers": list(buyers)  # Convert Set back to a List for JSON
        })

    return analytics
