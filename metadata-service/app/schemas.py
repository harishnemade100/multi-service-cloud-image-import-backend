from pydantic import BaseModel

class ImageCreate(BaseModel):
    name: str
    external_id: str
    size: int | None
    mime_type: str
    storage_path: str
    source: str
