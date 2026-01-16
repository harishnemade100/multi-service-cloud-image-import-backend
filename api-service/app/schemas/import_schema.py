from pydantic import BaseModel, HttpUrl

class ImportRequest(BaseModel):
    folder_url: HttpUrl
