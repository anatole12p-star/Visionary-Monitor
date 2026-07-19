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
de
