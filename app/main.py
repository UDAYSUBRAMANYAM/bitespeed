from fastapi import FastAPI, Depends
from sqlalchemy.orm import Session

from .database import engine, Base, SessionLocal
from .services import identify_contact
from .schemas import IdentifyRequest, IdentifyResponse
from .routes import router as crud_router

Base.metadata.create_all(bind=engine)

app = FastAPI()


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@app.get("/")
def root():
    return {"status": "running"}

    
@app.post("/identify", response_model=IdentifyResponse)
def identify(request: IdentifyRequest, db: Session = Depends(get_db)):
    return identify_contact(db, request.email, request.phoneNumber)

app.include_router(crud_router)