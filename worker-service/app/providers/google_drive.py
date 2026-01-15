import requests
from config import GOOGLE_API_KEY

def fetch_images(folder_url: str):
    folder_id = folder_url.split("folders/")[1]
    params = {
        "q": f"'{folder_id}' in parents",
        "fields": "files(id,name,mimeType,size)",
        "key": GOOGLE_API_KEY
    }
    r = requests.get("https://www.googleapis.com/drive/v3/files", params=params)
    r.raise_for_status()

    images = []
    for f in r.json()["files"]:
        if f["mimeType"].startswith("image/"):
            stream = requests.get(
                f"https://www.googleapis.com/drive/v3/files/{f['id']}?alt=media&key={GOOGLE_API_KEY}",
                stream=True
            ).raw
            images.append({
                "name": f["name"],
                "external_id": f["id"],
                "size": f.get("size"),
                "mime_type": f["mimeType"],
                "stream": stream
            })
    return images
