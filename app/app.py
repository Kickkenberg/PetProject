from flask import Flask, jsonify
from prometheus_client import Counter, generate_latest, CONTENT_TYPE_LATEST
import os
import logging

# Basic logging to stdout
logging.basicConfig(level=logging.INFO)

app = Flask(__name__)

# Environment variables
APP_NAME = os.getenv("APP_NAME", "devops-app")
APP_PORT = int(os.getenv("APP_PORT", 8080))

# Prometheus metrics
REQUEST_COUNT = Counter(
    "app_requests_total",
    "Total number of HTTP requests",
    ["method", "endpoint"]
)

@app.before_request
def before_request():
    REQUEST_COUNT.labels(method="UNKNOWN", endpoint="UNKNOWN").inc()

@app.route("/")
def index():
    logging.info("Main endpoint called")
    REQUEST_COUNT.labels(method="GET", endpoint="/").inc()
    return jsonify({
        "app": APP_NAME,
        "status": "running"
    })

@app.route("/health")
def health():
    return jsonify({"status": "ok"})

@app.route("/metrics")
def metrics():
    return generate_latest(), 200, {"Content-Type": CONTENT_TYPE_LATEST}

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=APP_PORT)
