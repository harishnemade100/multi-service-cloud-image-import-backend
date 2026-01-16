import requests
import logging
from config import METADATA_SERVICE_URL

def save_image_metadata(payload: dict):
    response = requests.post(
        f"{METADATA_SERVICE_URL}/images",
        json=payload,
        timeout=5
    )

    if response.status_code >= 400:
        logging.error(
            "Metadata service rejected payload",
            extra={"payload": payload, "status": response.status_code}
        )
        response.raise_for_status()
