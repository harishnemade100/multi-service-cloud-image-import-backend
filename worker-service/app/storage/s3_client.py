import boto3
import uuid
from config import AWS_REGION, S3_BUCKET_NAME

s3 = boto3.client("s3", region_name=AWS_REGION)

def upload_file(file_stream, filename: str) -> str:
    key = f"images/{uuid.uuid4()}-{filename}"

    s3.upload_fileobj(
        file_stream,
        S3_BUCKET_NAME,
        key
    )

    return f"s3://{S3_BUCKET_NAME}/{key}"
