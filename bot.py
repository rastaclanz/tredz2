import os
import requests

TOKEN = os.getenv("TOKEN")
CHAT_ID = os.getenv("CHAT_ID")

def kirim_berita(pesan):
    url = f"https://api.telegram.org/bot{TOKEN}/sendMessage"
    data = {"chat_id": CHAT_ID, "text": pesan}
    r = requests.post(url, data=data)
    print(r.text)

if __name__ == "__main__":
    kirim_berita("📢 Ini contoh kiriman berita trending dari bot di Railway!")
