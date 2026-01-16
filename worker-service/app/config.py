import os

AWS_REGION = os.getenv("AWS_REGION")
S3_BUCKET_NAME = os.getenv("S3_BUCKET_NAME")

METADATA_SERVICE_URL = os.getenv("METADATA_SERVICE_URL")

MAX_RETRIES = int(os.getenv("MAX_RETRIES", 3))
