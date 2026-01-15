import os

REDIS_URL = os.getenv("REDIS_URL", "redis://redis:6379/0")
GOOGLE_API_KEY = os.getenv("GOOGLE_API_KEY")
S3_BUCKET = os.getenv("S3_BUCKET", "images")
S3_ENDPOINT = os.getenv("S3_ENDPOINT", "http://minio:9000")
AWS_ACCESS_KEY_ID = os.getenv("AWS_ACCESS_KEY_ID", "minio")
AWS_SECRET_ACCESS_KEY = os.getenv("AWS_SECRET_ACCESS_KEY", "minio123")
METADATA_SERVICE_URL = os.getenv("METADATA_SERVICE_URL", "http://metadata:8000")
