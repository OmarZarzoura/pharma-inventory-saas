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

@router.get("/", response_model=list[schemas.Client])
def list_clients(db: Session = Depends(get_db)):
    return db.query(models.Client).all()

@router.post("/", response_model=schemas.Client)
def create_client(item: schemas.ClientIn, db: Session = Depends(get_db)):
    c = models.Client(**item.model_dump())
    db.add(c); db.commit(); db.refresh(c)
    return c
