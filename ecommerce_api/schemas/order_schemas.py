from pydantic import BaseModel, Field, EmailStr
from typing import List


class OrderItemSchema(BaseModel):
    product_id: int = Field(..., gt=0,
                            description="The unique ID of the product")
    quantity: int = Field(..., gt=0, le=100,
                          description="Quantity must be between 1 and 100")


class OrderCreateSchema(BaseModel):
    customer_email: EmailStr = Field(..., example="buyer@example.com")
    items: List[OrderItemSchema] = Field(..., min_length=1,
                                         description="An order must have at least one item")


class OrderResponseSchema(BaseModel):
    order_id: int
    status: str = "processing"
    total_price: float

    class Config:
        # This allows Pydantic to read data even if it's a database object, not just a dict
        from_attributes = True
