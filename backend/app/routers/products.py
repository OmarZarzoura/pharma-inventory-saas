from fastapi import APIRouter, Depends, HTTPException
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

@router.get("/", response_model=list[schemas.Product])
def list_products(db: Session = Depends(get_db)):
    return db.query(models.Product).all()

@router.post("/", response_model=schemas.Product)
def create_product(item: schemas.ProductIn, db: Session = Depends(get_db)):
    p = models.Product(**item.model_dump())
    db.add(p); db.commit(); db.refresh(p)
    return p
