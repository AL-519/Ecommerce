# api/products.py
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from core.dependencies import get_db, require_admin
from models.order_models import Product
from models.user_models import User

router = APIRouter(prefix="/products", tags=["Products"])

# PUBLIC ROUTE: Anyone can view the catalog


@router.get("/")
def get_all_products(db: Session = Depends(get_db)):
    return db.query(Product).all()

# ADMIN ROUTE: Only admins can add new inventory


@router.post("/")
def create_product(
    name: str,
    price: float,
    inventory: int,
    db: Session = Depends(get_db),
    admin: User = Depends(require_admin)  # <-- The magic security lock
):
    new_product = Product(name=name, price=price, inventory_count=inventory)
    db.add(new_product)
    db.commit()
    db.refresh(new_product)
    return {"message": "Product added successfully", "product": new_product}


@router.put("/{product_id}")
def update_product(
    product_id: int,
    name: str,
    price: float,
    inventory: int,
    db: Session = Depends(get_db),
    admin: User = Depends(require_admin)  # <-- Security Lock
):
    product = db.query(Product).filter(Product.id == product_id).first()
    if not product:
        raise HTTPException(status_code=404, detail="Product not found")

    product.name = name
    product.price = price
    product.inventory_count = inventory

    db.commit()
    db.refresh(product)
    return {"message": "Product updated successfully", "product": product}


@router.delete("/{product_id}")
def delete_product(
    product_id: int,
    db: Session = Depends(get_db),
    admin: User = Depends(require_admin)  # <-- Security Lock
):
    product = db.query(Product).filter(Product.id == product_id).first()
    if not product:
        raise HTTPException(status_code=404, detail="Product not found")

    db.delete(product)
    db.commit()
    return {"message": "Product deleted successfully"}
