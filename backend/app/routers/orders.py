from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from ..db import SessionLocal
from .. import models, schemas

router = APIRouter()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.get("/", response_model=list[schemas.Order])
def list_orders(db: Session = Depends(get_db)):
    return db.query(models.Order).all()

@router.post("/", response_model=schemas.Order)
def create_order(item: schemas.OrderIn, db: Session = Depends(get_db)):
    o = models.Order(**item.model_dump())
    db.add(o); db.commit(); db.refresh(o)
    # decrement stock
    p = db.query(models.Product).get(o.product_id)
    if p: 
        p.stock = max(0, (p.stock or 0) - o.qty)
        db.commit()
    return o
