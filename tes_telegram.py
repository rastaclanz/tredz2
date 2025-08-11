import os
import requests

TOKEN = os.getenv("TOKEN")
CHAT_ID = os.getenv("CHAT_ID")

pesan = "✅ Bot Telegram berhasil terhubung dari Railway!"

url = f"https://api.telegram.org/bot{TOKEN}/sendMessage"
data = {"chat_id": CHAT_ID, "text": pesan}

response = requests.post(url, data=data)

if response.status_code == 200:
    print("Pesan terkirim! Cek Telegram kamu.")
else:
    print("Gagal mengirim pesan:", response.text)
