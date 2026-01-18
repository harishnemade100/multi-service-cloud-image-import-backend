from sqlalchemy import Column, Integer, String, DateTime
from sqlalchemy.sql import func

from shared.db.database import Base


class Image(Base):
    __tablename__ = "images"

    id = Column(Integer, primary_key=True, index=True)
    job_id = Column(String(36), index=True, nullable=False)
    source = Column(String(50), nullable=False)
    file_name = Column(String(255), nullable=False)
    status = Column(String(50), default="processed")
    created_at = Column(DateTime(timezone=True), server_default=func.now())