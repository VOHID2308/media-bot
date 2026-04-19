import requests
import os
from config import AUDD_API_TOKEN

def recognize_music(file_path):
    """Audio fayldan qoshiqni aniqlaydi"""
    url = "https://api.audd.io/"
    data = {
        "api_token": AUDD_API_TOKEN,
        "return": "apple_music,spotify",
    }
    with open(file_path, "rb") as f:
        files = {"file": f}
        response = requests.post(url, data=data, files=files)
    result = response.json()
    if result and result.get("result"):
        song = result["result"]
        return f"🎶 Topildi: {song['artist']} — {song['title']}\n🔗 {song.get('song_link', 'Havola mavjud emas')}"
    else:
        return "❌ Qoshiq aniqlanmadi."
