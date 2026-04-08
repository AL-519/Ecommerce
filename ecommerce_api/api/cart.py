# api/cart.py
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from core.dependencies import get_db, get_current_user
from models.user_models import User
from models.cart_models import Cart, CartItem
from models.order_models import Product
from schemas.cart_schemas import CartItemCreate, CartResponse

router = APIRouter(prefix="/cart", tags=["Cart"])


def get_or_create_cart(db: Session, user_id: int):
    cart = db.query(Cart).filter(Cart.user_id == user_id).first()
    if not cart:
        cart = Cart(user_id=user_id)
        db.add(cart)
        db.commit()
        db.refresh(cart)
    return cart


@router.get("/", response_model=CartResponse)
def view_cart(db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    return get_or_create_cart(db, current_user.id)


@router.post("/add")
def add_item_to_cart(item: CartItemCreate, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    cart = get_or_create_cart(db, current_user.id)
    product = db.query(Product).filter(Product.id == item.product_id).first()

    if not product:
        raise HTTPException(status_code=404, detail="Product not found")
    if product.inventory_count < item.quantity:
        raise HTTPException(
            status_code=400, detail=f"Only {product.inventory_count} items left in stock.")

    existing_item = db.query(CartItem).filter(
        CartItem.cart_id == cart.id, CartItem.product_id == item.product_id).first()

    if existing_item:
        existing_item.quantity += item.quantity
    else:
        new_item = CartItem(
            cart_id=cart.id, product_id=item.product_id, quantity=item.quantity)
        db.add(new_item)

    db.commit()
    return {"message": "Added to cart"}

# --- NEW: Update specific quantity ---


@router.put("/update")
def update_cart_item(item: CartItemCreate, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    cart = get_or_create_cart(db, current_user.id)
    existing_item = db.query(CartItem).filter(
        CartItem.cart_id == cart.id, CartItem.product_id == item.product_id).first()

    if not existing_item:
        raise HTTPException(status_code=404, detail="Item not in cart")

    # If quantity drops to 0, completely remove it
    if item.quantity <= 0:
        db.delete(existing_item)
    else:
        product = db.query(Product).filter(
            Product.id == item.product_id).first()
        if product.inventory_count < item.quantity:
            raise HTTPException(
                status_code=400, detail=f"Only {product.inventory_count} items left in stock.")
        existing_item.quantity = item.quantity

    db.commit()
    return {"message": "Cart updated"}

# --- NEW: Remove item completely ---


@router.delete("/remove/{product_id}")
def remove_cart_item(product_id: int, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    cart = get_or_create_cart(db, current_user.id)
    existing_item = db.query(CartItem).filter(
        CartItem.cart_id == cart.id, CartItem.product_id == product_id).first()

    if existing_item:
        db.delete(existing_item)
        db.commit()

    return {"message": "Item removed from cart"}
