from pydantic import BaseModel

class MenuCreate(BaseModel):
    name: str
    price: int
    category: str

class OrderCreate(BaseModel):
    customer_name: str
    item_name: str
    quantity: int
    total_price: int