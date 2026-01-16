from pydantic import BaseModel

class ImageCreate(BaseModel):
    name: str
    google_drive_id: str
    size: int
    mime_type: str
    storage_path: str
    source: str

class ImageOut(ImageCreate):
    id: int

    class Config:
        from_attributes = True
