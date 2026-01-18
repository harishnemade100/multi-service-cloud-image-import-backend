import json
import logging
import redis

from shared.db.database import SessionLocal
from shared.db.models import Image

logging.basicConfig(level=logging.INFO)

REDIS_HOST = "redis"
REDIS_PORT = 6379
QUEUE_NAME = "import_jobs"


def process_job(job: dict):
    logging.info(f"Processing job {job['job_id']}")

    db = SessionLocal()
    try:
        image = Image(
            job_id=job["job_id"],
            source=job["source"],
            file_name=job.get("file_name", "unknown.jpg"),
            status="processed",
        )

        db.add(image)
        db.commit()

        logging.info(f"Saved image record for job {job['job_id']}")

    except Exception as e:
        db.rollback()
        logging.exception("Failed to process job")

    finally:
        db.close()


def main():
    logging.info("Worker started")

    r = redis.Redis(host=REDIS_HOST, port=REDIS_PORT, decode_responses=True)

    while True:
        _, raw_job = r.blpop(QUEUE_NAME)
        job = json.loads(raw_job)
        process_job(job)


if __name__ == "__main__":
    main()
