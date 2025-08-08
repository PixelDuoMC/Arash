import os
import requests
import time
import openai

BOT_TOKEN = os.getenv("BOT_TOKEN")
OPENAI_KEY = os.getenv("OPENAI_KEY")

openai.api_key = OPENAI_KEY
BASE_URL = f"https://messenger.splus.ir/api/{BOT_TOKEN}"

def get_updates(offset=None):
    params = {"offset": offset} if offset else {}
    r = requests.get(f"{BASE_URL}/getUpdates", params=params)
    return r.json()

def send_message(chat_id, text):
    requests.post(f"{BASE_URL}/sendMessage", json={
        "chat_id": chat_id,
        "text": text
    })

def send_photo(chat_id, photo_url, caption=""):
    requests.post(f"{BASE_URL}/sendPhoto", json={
        "chat_id": chat_id,
        "photo": photo_url,
        "caption": caption
    })

def ask_gpt(prompt):
    response = openai.ChatCompletion.create(
        model="gpt-3.5-turbo",
        messages=[{"role": "user", "content": prompt}]
    )
    return response.choices[0].message["content"]

def main():
    last_update_id = None
    while True:
        updates = get_updates(last_update_id)
        if updates.get("ok") and updates.get("result"):
            for item in updates["result"]:
                last_update_id = item["update_id"] + 1
                if "message" in item:
                    chat_id = item["message"]["chat_id"]
                    text = item["message"]["text"].strip()

                    if text == "/میم":
                        # لینک یه عکس میم آماده
                        meme_url = "https://i.imgflip.com/30b1gx.jpg"
                        send_photo(chat_id, meme_url, caption="میم براتون 😄")
                    else:
                        reply = ask_gpt(text)
                        send_message(chat_id, reply)
        time.sleep(1)

if __name__ == "__main__":
    main()
