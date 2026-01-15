import json
import redis
from providers.google_drive import fetch_images as gdrive
from providers.dropbox import fetch_images as dropbox
from storage.s3_client import upload_stream
from services.metadata_client import save_metadata
from config import REDIS_URL

redis_client = redis.Redis.from_url(REDIS_URL, decode_responses=True)

def run_worker():
    while True:
        _, job = redis_client.brpop("import_jobs")
        payload = json.loads(job)
        job_id = payload["job_id"]

        redis_client.hset(f"job:{job_id}", "status", "IN_PROGRESS")

        try:
            files = gdrive(payload["folder_url"]) if payload["source"] == "google_drive" else dropbox(payload["folder_url"])

            for f in files:
                path = upload_stream(f["name"], f["stream"])
                save_metadata({
                    "name": f["name"],
                    "external_id": f["external_id"],
                    "size": f["size"],
                    "mime_type": f["mime_type"],
                    "storage_path": path,
                    "source": payload["source"]
                })

            redis_client.hset(f"job:{job_id}", "status", "COMPLETED")
        except Exception:
            redis_client.hset(f"job:{job_id}", "status", "FAILED")
