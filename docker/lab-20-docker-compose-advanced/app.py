import os
import time
import redis
from flask import Flask
app = Flask(__name__)
redis_host = os.getenv("REDIS_HOST", "redis")
cache = redis.Redis(host=redis_host, port=6379, decode_responses=True)
@app.route("/")
def home():
    try:
        visits = cache.incr("visits")
        return f"Hello from Docker Compose Lab 20! Visits: {visits}"
    except redis.RedisError:
        return "Redis is not ready", 503
@app.route("/health")
def health():
    try:
        cache.ping()
        return "healthy", 200
    except redis.RedisError:
        return "unhealthy", 503
if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
