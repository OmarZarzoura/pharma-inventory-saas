from pydantic import BaseModel
from datetime import datetime

class ProductIn(BaseModel):
    name: str
    sku: str
    price: float
    stock: int

class Product(ProductIn):
    id: int
    class Config:
        from_attributes = True

class ClientIn(BaseModel):
    name: str
    phone: str
    city: str

class Client(ClientIn):
    id: int
    class Config:
        from_attributes = True

class OrderIn(BaseModel):
    client_id: int
    product_id: int
    qty: int

class Order(OrderIn):
    id: int
    created_at: datetime
    class Config:
        from_attributes = True
