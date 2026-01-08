from flask import Flask
import os

app = Flask(__name__)


@app.route("/")
def home():
    return f"Env: {os.getenv('APP_ENV', 'unknown')}"


@app.route("/health")
def health():
    return "ok", 200
