from fastapi import APIRouter
from app.queue.redis_queue import get_job

router = APIRouter(prefix="/jobs")

@router.get("/{job_id}")
def job_status(job_id: str):
    return get_job(job_id)
