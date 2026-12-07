import os
import json
import hmac
import hashlib
import threading
from urllib.parse import parse_qsl

import telebot
from telebot.types import InlineKeyboardMarkup, InlineKeyboardButton, WebAppInfo
from flask import Flask, render_template, request, jsonify
from dotenv import load_dotenv

from database import init_db, get_user, add_click

load_dotenv(override=True)

TOKEN = "".join(os.getenv("BOT_TOKEN", "").split())
WEBAPP_URL = os.getenv("WEBAPP_URL", "").strip()

app = Flask(__name__)
init_db()

bot = telebot.TeleBot(TOKEN) if TOKEN else None

def verify_init_data(init_data):
    if not TOKEN or not init_data:
        return None

    try:
        data = dict(parse_qsl(init_data, keep_blank_values=True))
        received_hash = data.pop("hash", None)

        if not received_hash:
            return None

        check_string = "\n".join(
            f"{k}={v}" for k, v in sorted(data.items())
        )

        secret = hmac.new(
            b"WebAppData", TOKEN.encode(), hashlib.sha256
        ).digest()

        calculated = hmac.new(
            secret, check_string.encode(), hashlib.sha256
        ).hexdigest()

        if not hmac.compare_digest(calculated, received_hash):
            return None

        user = json.loads(data.get("user", "{}"))

        if not user.get("id"):
            return None

        return user
    except Exception:
        return None

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/health")
def health():
    return {"status": "ok", "project": "StarClick"}

@app.route("/api/state")
def state():
    user = verify_init_data(request.headers.get("X-Telegram-Init-Data"))
    if not user:
        return jsonify({"error": "Telegram authentication required"}), 401
    return jsonify(get_user(user))

@app.route("/api/click", methods=["POST"])
def click():
    user = verify_init_data(request.headers.get("X-Telegram-Init-Data"))
    if not user:
        return jsonify({"error": "Telegram authentication required"}), 401
    return jsonify(add_click(user))

if bot:
    @bot.message_handler(commands=["start"])
    def start(message):
        kb = InlineKeyboardMarkup()
        if WEBAPP_URL.startswith("https://"):
            kb.add(InlineKeyboardButton(
                "🎅 STARCLICK O‘YINNI OCHISH",
                web_app=WebAppInfo(url=WEBAPP_URL)
            ))
            bot.send_message(
                message.chat.id,
                "⭐ StarClick o‘yiniga xush kelibsiz!\n\n"
                "🎅 Bossni yenging va virtual yulduzlar yig‘ing!",
                reply_markup=kb
            )
        else:
            bot.send_message(
                message.chat.id,
                "StarClick tayyorlanmoqda. Mini App manzili hali sozlanmagan."
            )

def run_bot():
    if bot:
        bot.infinity_polling(skip_pending=True, timeout=30)

if bot:
    threading.Thread(target=run_bot, daemon=True, name="telegram-bot").start()

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=int(os.getenv("PORT", 5000)))
