from flask import Flask, request
import requests

app = Flask(__name__)

# ===== REPLACE THESE WITH YOUR DETAILS =====
BOT_TOKEN = "PASTE_YOUR_BOT_TOKEN_HERE"
CHAT_ID = "PASTE_YOUR_CHAT_ID_HERE"

# ===== FUNCTION TO SEND TELEGRAM MESSAGE =====
def send_telegram(message):
    url = f"https://api.telegram.org/bot{BOT_TOKEN}/sendMessage"
    data = {
        "chat_id": CHAT_ID,
        "text": message
    }
    requests.post(url, data=data)

# ===== WEBHOOK ROUTE (RECEIVES SIGNALS FROM TRADINGVIEW) =====
@app.route('/webhook', methods=['POST'])
def webhook():
    data = request.json

    signal = data.get("signal", "UNKNOWN")
    price = data.get("price", "N/A")
    pair = data.get("pair", "Asset")

    # ===== MESSAGE FORMAT =====
    message = f"""
🚨 SNIPER PRO SIGNAL 🚨

📊 Asset: {pair}
📈 Signal: {signal}
💰 Price: {price}

⏱ Timeframe: 1 Minute
⚡ Act quickly
"""

    send_telegram(message)
    return "OK"

# ===== OPTIONAL TEST ROUTE =====
@app.route('/')
def home():
    return "Bot is running ✅"

# ===== RUN SERVER =====
if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
