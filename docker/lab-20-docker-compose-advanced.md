# Docker Lab 20 — Docker Compose Advanced

## 1. Introduction

This lab demonstrates a multi-container application using Flask and Redis with Docker Compose.

## 2. Project structure

- Dockerfile: builds the Flask application image.
- app.py: Flask application that stores visit counts in Redis.
- requirements.txt: Python dependencies.
- compose.yaml: defines the web and Redis services.

## 3. Docker Compose configuration

- The web service is built from the project Dockerfile and exposed on port 8090.
- The REDIS_HOST environment variable is set to redis.
- The Redis service uses the redis:7-alpine image.
- Redis enables append-only file persistence.
- The named volume redis-data stores Redis data in /data.
- Health checks verify that Redis and the Flask application are healthy.
- The web service waits for Redis to become healthy.

## 4. Build and start

Run `docker compose up -d --build` to build the image and start both services.

## 5. Verification

- `docker compose ps` showed both services as healthy.
- `curl http://localhost:8090` returned an increasing visit count.
- `docker compose exec web printenv REDIS_HOST` returned redis.
- After `docker compose down` and starting the services again, the visit count continued from its previous value.
- The named volume `docker-lab20_redis-data` preserved the Redis data.

## 6. Cleanup

Run `docker compose down` to stop and remove the containers and network. The named volume remains because the `-v` option was not used.

## 7. Conclusion

This lab practiced Docker Compose multi-container applications, service dependencies, environment variables, health checks, and persistent volumes.
