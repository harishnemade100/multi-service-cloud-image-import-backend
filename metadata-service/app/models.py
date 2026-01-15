from sqlalchemy import Column, Integer, String, DateTime, Index
from database import Base
from datetime import datetime

class Image(Base):
    __tablename__ = "images"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(255), nullable=False)
    external_id = Column(String(255), unique=True, nullable=False)
    size = Column(Integer)
    mime_type = Column(String(100))
    storage_path = Column(String(512))
    source = Column(String(50))
    created_at = Column(DateTime, default=datetime.utcnow)

    __table_args__ = (
        Index("idx_source", "source"),
    )
