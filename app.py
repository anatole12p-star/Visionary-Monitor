from flask import Flask, request
import time
import threading
import requests
import os

app = Flask(__name__)

WEBHOOK_URL = os.environ["WEBHOOK_URL"]

last_heartbeat = time.time()
offline = False

@app.route("/")
def home():
    return "Visionary Monitor is online!"

@app.route("/heartbeat", methods=["POST"])
def heartbeat():
    global last_heartbeat
    last_heartbeat = time.time()
    return "OK", 200

def monitor():
    global offline

    while True:
        if time.time() - last_heartbeat > 120:
            if not offline:
                requests.post(
                    WEBHOOK_URL,
                    json={"content": "🔴 **Visionary Bot is OFFLINE!**"}
                )
                offline = True
        else:
            if offline:
                requests.post(
                    WEBHOOK_URL,
                    json={"content": "🟢 **Visionary Bot is back ONLINE!**"}
                )
                offline = False

        time.sleep(15)

threading.Thread(target=monitor, daemon=True).start()

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=int(os.environ.get("PORT", 10000)))
