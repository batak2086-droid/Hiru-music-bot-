
import os
import requests
from dotenv import load_dotenv

load_dotenv()

TOKEN = os.getenv("BOT_TOKEN")
API = f"https://api.telegram.org/bot{TOKEN}/"

def send_message(chat_id, text):
    requests.post(
        API + "sendMessage",
        data={"chat_id": chat_id, "text": text},
        timeout=20
    )

offset = 0
print("HIRU MUSIC BOT is running...")

while True:
    try:
        response = requests.get(
            API + "getUpdates",
            params={"offset": offset, "timeout": 30},
            timeout=35
        ).json()

        for update in response.get("result", []):
            offset = update["update_id"] + 1
            message = update.get("message", {})
            chat_id = message.get("chat", {}).get("id")
            command = message.get("text", "").split()[0].lower() if message.get("text") else ""

            if not chat_id:
                continue

            if command == "/start":
                send_message(chat_id, "🎵 Welcome to HIRU MUSIC BOT!")

            elif command == "/help":
                send_message(chat_id, "Commands:\n/start\n/help\n/ping")

            elif command == "/ping":
                send_message(chat_id, "🏓 HIRU MUSIC BOT is online!")

    except Exception as e:
        print("Error:", e)

