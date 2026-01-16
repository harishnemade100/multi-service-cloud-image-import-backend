from fastapi import FastAPI, Depends
from sqlalchemy.orm import Session

from .database import SessionLocal
from .models import Image
from .schemas import ImageCreate, ImageOut
from .init_db import init_db

import logging
logging.basicConfig(level=logging.INFO)

app = FastAPI(title="Metadata Service")

@app.on_event("startup")
def startup():
    init_db()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@app.post("/images", response_model=ImageOut)
def create_image(image: ImageCreate, db: Session = Depends(get_db)):
    obj = Image(**image.dict())
    db.add(obj)
    db.commit()
    db.refresh(obj)
    return obj

@app.get("/images", response_model=list[ImageOut])
def list_images(db: Session = Depends(get_db)):
    return db.query(Image).all()
