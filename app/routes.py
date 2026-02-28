from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from .database import SessionLocal
from . import crud

router = APIRouter(prefix="/contacts", tags=["CRUD"])


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@router.post("/")
def create(email: str = None, phone: str = None, db: Session = Depends(get_db)):
    return crud.create_contact(db, email=email, phone=phone)


@router.get("/")
def get_all(db: Session = Depends(get_db)):
    return db.query(crud.models.Contact).all()


@router.get("/search")
def search(email: str = None, phone: str = None, db: Session = Depends(get_db)):
    return crud.get_contacts_by_email_or_phone(db, email, phone)