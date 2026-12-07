# Docker Lab 23 — Health Checks

## Objective

Learn how to use Docker HEALTHCHECK to monitor whether a container application is healthy.

## Project files

- `app.py` — Flask application with home and health endpoints
- `requirements.txt` — Python dependencies
- `Dockerfile` — Image with a working health check
- `Dockerfile.unhealthy` — Test image with a failing health check

## Build the healthy image

~~~bash
docker build -t lab23-healthcheck .
~~~

## Run the healthy container

~~~bash
docker run -d --name lab23-web -p 8093:5000 lab23-healthcheck
~~~

## Test the application

~~~bash
curl http://localhost:8093/
curl http://localhost:8093/health
docker ps
~~~

The health endpoint returns a healthy status. Docker reports the container as healthy.

## Inspect health status

~~~bash
docker inspect --format='{{.State.Health.Status}}' lab23-web
~~~

## Test an unhealthy container

Build the image with the failing health check:

~~~bash
docker build -f Dockerfile.unhealthy -t lab23-unhealthy .
~~~

Run the test container:

~~~bash
docker run -d --name lab23-broken -p 8094:5000 lab23-unhealthy
~~~

Inspect its health status after the health checks have run:

~~~bash
docker inspect --format='{{.State.Health.Status}}' lab23-broken
~~~

The container can still be running while its health status is unhealthy.

## Key lessons

- HEALTHCHECK allows Docker to monitor an application's health.
- A successful health check reports `healthy`.
- Repeated failed checks can report `unhealthy`.
- A container may be running but unhealthy.
- `docker inspect` can show the health status and check results.

## Cleanup

~~~bash
docker rm -f lab23-web lab23-broken
~~~

