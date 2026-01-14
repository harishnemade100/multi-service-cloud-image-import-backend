from pydantic import BaseModel

class JobStatus(BaseModel):
    status: str