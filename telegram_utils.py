import requests
import os
from dotenv import load_dotenv

load_dotenv()

TELEGRAM_BOT_TOKEN = os.getenv("TELEGRAM_BOT_TOKEN")
TELEGRAM_CHAT_ID = os.getenv("TELEGRAM_CHAT_ID")

def send_telegram_message(message: str) -> None:
    """Send a message via Telegram bot."""
    url = f"https://api.telegram.org/bot{TELEGRAM_BOT_TOKEN}/sendMessage"
    payload = {
        "chat_id": TELEGRAM_CHAT_ID,
        "text": message
    }
    response = requests.post(url, data=payload, verify=False)
    if response.status_code != 200:
        raise Exception(f"Failed to send message: {response.text}")

def get_latest_message():
    """Retrieve the latest message sent to the Telegram bot."""
    url = f"https://api.telegram.org/bot{TELEGRAM_BOT_TOKEN}/getUpdates"
    response = requests.get(url, verify=False)
    if response.status_code != 200:
        raise Exception(f"Failed to get updates: {response.text}")
    
    updates = response.json().get("result", [])
    if not updates:
        return None
    
    latest_message = updates[-1]["message"]["text"]
    return latest_message
