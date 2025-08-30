import os
import random
import requests
from config import PEXELS_API_KEY, PIXABAY_IMAGE_KEY, PIXABAY_VIDEO_KEY

def fetch_from_pexels(query="trending", media_type="video"):
    headers = {"Authorization": PEXELS_API_KEY}
    url = f"https://api.pexels.com/videos/search?query={query}&per_page=10" if media_type == "video" else f"https://api.pexels.com/v1/search?query={query}&per_page=10"
    response = requests.get(url, headers=headers)
    data = response.json()

    if media_type == "video":
        videos = [v["video_files"][0]["link"] for v in data.get("videos", [])]
        return random.choice(videos) if videos else None
    else:
        photos = [p["src"]["original"] for p in data.get("photos", [])]
        return random.choice(photos) if photos else None

def fetch_from_pixabay(query="trending", media_type="video"):
    key = PIXABAY_VIDEO_KEY if media_type == "video" else PIXABAY_IMAGE_KEY
    url = f"https://pixabay.com/api/videos/?key={key}&q={query}" if media_type == "video" else f"https://pixabay.com/api/?key={key}&q={query}&image_type=photo"
    response = requests.get(url)
    data = response.json()

    if media_type == "video":
        hits = data.get("hits", [])
        if hits:
            return random.choice(hits)["videos"]["medium"]["url"]
    else:
        hits = data.get("hits", [])
        if hits:
            return random.choice(hits)["largeImageURL"]
    return None
