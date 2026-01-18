import uuid
from fastapi import APIRouter
from app.schemas.import_schema import ImportRequest
from app.queue.redis_queue import enqueue_job, init_job

router = APIRouter(prefix="/import")

@router.post("/google-drive")
def import_google_drive(req: ImportRequest):
    job_id = str(uuid.uuid4())
    init_job(job_id)
    enqueue_job({
        "job_id": job_id,
        "source": "google_drive",
        "folder_url":str(req.folder_url) 
    })
    return {"job_id": job_id}

@router.post("/dropbox")
def import_dropbox(req: ImportRequest):
    job_id = str(uuid.uuid4())
    init_job(job_id)
    enqueue_job({
        "job_id": job_id,
        "source": "dropbox",
        "folder_url": str(req.folder_url) 
    })
    return {"job_id": job_id}
