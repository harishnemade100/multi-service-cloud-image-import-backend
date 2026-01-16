import logging
from utils.retry import retry
from storage.s3_client import upload_file
from clients.metadata_client import save_image_metadata

def process_image(file):
    """
    file object must contain:
    - id
    - name
    - size
    - mime_type
    - content (bytes or stream)
    """

    def task():
        storage_path = upload_file(
            file_stream=file.content,
            filename=file.name
        )

        metadata = {
            "name": file.name,
            "google_drive_id": file.id,
            "size": file.size,
            "mime_type": file.mime_type,
            "storage_path": storage_path,
            "source": "google_drive"
        }

        save_image_metadata(metadata)

        logging.info(
            "Image imported",
            extra={"google_drive_id": file.id}
        )

    retry(task)
