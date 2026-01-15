import requests
from config import METADATA_SERVICE_URL

def save_metadata(payload: dict):
    requests.post(f"{METADATA_SERVICE_URL}/images", json=payload)
