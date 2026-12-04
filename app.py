from datetime import datetime, timezone
import os
from flask import Flask, jsonify, Response, request
from prometheus_client import Counter,generate_latest,CONTENT_TYPE_LATEST
app = Flask(__name__)
REQUESTS = Counter(
    "app_requests_total","total requests",["method","endpoint","status"]
)
@app.after_request
def count_requests(response):
    REQUESTS.labels(request.method, request.path, response.status_code).inc()
    return response


@app.route("/")
def home():
    return jsonify(
        {
            "application": "CloudOps Forge",
            "status": "running",
            "environment": os.getenv("APP_ENV", "development"),
            "timestamp": datetime.now(timezone.utc).isoformat(),
        }
    )


@app.route("/health")
def health():
    return jsonify({"status": "healthy"})


@app.route("/version")
def version():
    return jsonify({"version": "1.0.0"})

@app.route("/metrics")
def metrics():
    return Response(generate_latest(), mimetype=CONTENT_TYPE_LATEST)


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5001)