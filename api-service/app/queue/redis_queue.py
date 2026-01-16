import json
import redis
from app.config import REDIS_URL

redis_client = redis.Redis.from_url(REDIS_URL, decode_responses=True)

def enqueue_job(payload: dict):
    redis_client.lpush("import_jobs", json.dumps(payload))

def init_job(job_id: str):
    redis_client.hset(f"job:{job_id}", mapping={"status": "PENDING"})

def get_job(job_id: str):
    return redis_client.hgetall(f"job:{job_id}")
