from sqlalchemy import Column, String, BigInteger, Text, TIMESTAMP
from sqlalchemy.sql import func
from .database import Base

class Image(Base):
    __tablename__ = "images"

    id = Column(BigInteger, primary_key=True, autoincrement=True)
    name = Column(String(255), nullable=False)
    google_drive_id = Column(String(255), unique=True, nullable=False)
    size = Column(BigInteger, nullable=False)
    mime_type = Column(String(100), nullable=False)
    storage_path = Column(Text, nullable=False)
    source = Column(String(50), nullable=False)
    created_at = Column(TIMESTAMP, server_default=func.now())
