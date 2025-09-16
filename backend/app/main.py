from fastapi import FastAPI, HTTPException
from . import models, schemas, db
from .routers import products, clients, orders

app = FastAPI(title="Pharma Inventory API", version="0.1.0")

@app.on_event("startup")
def startup():
    db.init_db()

app.include_router(products.router, prefix="/products", tags=["products"])
app.include_router(clients.router, prefix="/clients", tags=["clients"])
app.include_router(orders.router, prefix="/orders", tags=["orders"])
