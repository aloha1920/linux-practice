from flask import Flask, jsonify
import os

app = Flask(__name__)
status = os.getenv("APP_STATUS", "healthy")

@app.route("/")
def index():
    app.logger.info("Root endpoint accessed")
    return jsonify(application="Lab16", status="running")

@app.route("/health")
def health():
    if status != "healthy":
        app.logger.error("Health check failed")
        return jsonify(status="unhealthy"), 500
    return jsonify(status="healthy"), 200

@app.route("/unhealthy")
def unhealthy():
    app.logger.warning("Unhealthy endpoint accessed")
    return jsonify(status="unhealthy"), 500

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
