from fastapi import FastAPI, Depends
from sqlalchemy.orm import Session
from database import Base, engine, get_db
from models import Image
from schemas import ImageCreate

Base.metadata.create_all(bind=engine)

app = FastAPI(title="Metadata Service (MySQL)")

@app.post("/images")
def create_image(img: ImageCreate, db: Session = Depends(get_db)):
    image = Image(**img.dict())
    db.add(image)
    db.commit()
    db.refresh(image)
    return image

@app.get("/images")
def list_images(
    source: str | None = None,
    limit: int = 50,
    offset: int = 0,
    db: Session = Depends(get_db)
):
    q = db.query(Image)
    if source:
        q = q.filter(Image.source == source)
    return q.limit(limit).offset(offset).all()
