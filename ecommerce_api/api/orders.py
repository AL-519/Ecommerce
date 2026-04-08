# api/orders.py
from fastapi import APIRouter, Depends, BackgroundTasks, HTTPException
from sqlalchemy.orm import Session
from schemas.order_schemas import OrderCreateSchema, OrderResponseSchema
from models.order_models import Product, Order, OrderItem
from core.dependencies import get_db, get_current_user
from models.user_models import User
from core.email_utils import send_real_confirmation_email

router = APIRouter(prefix="/orders", tags=["Orders"])

# --- Mock Services ---


def process_mock_payment(amount: float, token: str):
    """Simulates Stripe/Payment Gateway"""
    if token == "fail_card":
        raise Exception("Card declined by bank.")
    print(f"💳 [PAYMENT SUCCESS] Charged ${amount:.2f}")
    return True

# --- Main Route ---


@router.post("/")
def place_order(
    order_data: OrderCreateSchema,
    # <-- 1. CRITICAL: Added this parameter!
    background_tasks: BackgroundTasks,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)  # <-- The JWT lock
):
    total_price = 0.0

    # 2. SECURITY UPGRADE: Use the cryptographically verified email
    db_order = Order(customer_email=current_user.email, total_amount=0)
    db.add(db_order)

    try:
        for item in order_data.items:
            product = db.query(Product).with_for_update().filter(
                Product.id == item.product_id).first()

            if not product:
                raise ValueError(
                    f"Product ID {item.product_id} does not exist.")
            if product.inventory_count < item.quantity:
                raise ValueError(
                    f"Insufficient stock for {product.name}. Only {product.inventory_count} left.")

            product.inventory_count -= item.quantity
            total_price += (product.price * item.quantity)

            db_item = OrderItem(
                order=db_order, product_id=product.id, quantity=item.quantity)
            db.add(db_item)

        db_order.total_amount = total_price
        process_mock_payment(total_price, token="tok_success")

        db_order.status = "completed"
        db.commit()
        db.refresh(db_order)

    except ValueError as e:
        db.rollback()
        raise HTTPException(status_code=400, detail=str(e))
    except Exception as e:
        db.rollback()
        raise HTTPException(
            status_code=402, detail="Payment failed. Order cancelled and inventory restored.")

    # 3. Fire Background Task using the secure email
    background_tasks.add_task(
        send_real_confirmation_email,
        email_to=current_user.email,
        amount=total_price
    )

    return {
        "order_id": db_order.id,
        "status": db_order.status,
        "total_price": db_order.total_amount
    }

# api/orders.py (Add this to the bottom)


@router.get("/mine")
def get_my_orders(db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    """Fetches all past orders for the logged-in user."""

    # Query the database for orders belonging to this user's email
    orders = db.query(Order).filter(
        Order.customer_email == current_user.email).all()

    # Format the data nicely for the frontend
    order_history = []
    for order in orders:
        order_history.append({
            "id": order.id,
            "status": order.status,
            "total_amount": order.total_amount,
            "items": [
                {"product_id": item.product_id, "quantity": item.quantity}
                for item in order.items
            ]
        })

    return order_history
