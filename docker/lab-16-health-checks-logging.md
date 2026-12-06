# Docker Lab 16 — Health Checks & Logging

## 1. Introduction

This lab explores Docker container health monitoring and logging.
It demonstrates how to configure HEALTHCHECK, inspect container
health, simulate application failures, recover services, and
configure Docker logging with log rotation.

## 2. Learning Objectives

By completing this lab, we learned how to:

1. Configure Docker HEALTHCHECK in a Dockerfile.
2. Understand starting, healthy and unhealthy states.
3. Inspect health status and health history.
4. Distinguish application HTTP errors from container health.
5. Simulate application failure and recovery.
6. Inspect container logs.
7. Configure the json-file logging driver.
8. Configure log rotation with max-size and max-file.
9. Integrate health checks and logging with Docker Compose.
10. Verify and troubleshoot a containerized application.

## 3. Environment

| Component | Version / Configuration |
|---|---|
| Operating System | Windows with Ubuntu WSL2 |
| Virtualization | Intel VT-x enabled |
| Docker Desktop | 4.98.0 |
| Docker Engine | 29.9.2 |
| Docker CLI | 29.9.2 |
| Python | 3.12 |
| Flask | 3.1.1 |
| Base image | python:3.12-slim |

## 4. Project Structure

```text
lab-16-health-checks-logging/
├── app/
│   ├── app.py
│   ├── Dockerfile
│   └── requirements.txt
└── compose.yaml
```

## 5. Build the Docker Image

Build the Docker image:

```bash
docker build -t lab16-healthcheck:v1 ./app
docker images lab16-healthcheck
```

## 6. Run the Container

```bash
docker run -d \
  --name lab16-app \
  -p 8082:5000 \
  lab16-healthcheck:v1
```

Verify the container:

```bash
docker ps
docker inspect --format='{{.State.Health.Status}}' lab16-app
```

## 7. Docker Health Check

Docker HEALTHCHECK monitors the application inside a container.
It runs a command periodically and records whether the container is healthy.

The Dockerfile uses the following health check configuration:

```dockerfile
HEALTHCHECK --interval=10s --timeout=3s --start-period=5s --retries=3 \
 CMD python -c "import urllib.request; urllib.request.urlopen('http://127.0.0.1:5000/health', timeout=2)" || exit 1
```

Inspect the health status and health history:

```bash
docker inspect --format='{{.State.Health.Status}}' lab16-app
docker inspect --format='{{json .State.Health.Log}}' lab16-app
```

## 8. Application Endpoints

| Endpoint | Expected HTTP Status | Purpose |
|---|---:|---|
| `/` | 200 | Main application page |
| `/health` | 200 | Health check endpoint |
| `/unhealthy` | 500 | Simulates an application error |

Test the endpoints:

```bash
curl -i http://localhost:8082/
curl -i http://localhost:8082/health
curl -i http://localhost:8082/unhealthy
```

## 9. Failure Simulation

The `/unhealthy` endpoint returns HTTP 500, but this does not automatically make the container unhealthy.
Docker checks the configured `/health` endpoint, not every application endpoint.

To simulate an unhealthy container, start the application with APP_STATUS=unhealthy:

```bash
docker rm -f lab16-app
docker run -d --name lab16-app -p 8082:5000 -e APP_STATUS=unhealthy lab16-healthcheck:v1
```

Wait for the health check retries, then inspect the status:

```bash
docker inspect --format='{{.State.Health.Status}}' lab16-app
```

The container can remain running while its health status becomes unhealthy.

## 10. Container Recovery

Recreate the container without the failure environment variable:

```bash
docker rm -f lab16-app
docker run -d --name lab16-app -p 8082:5000 lab16-healthcheck:v1
```

Verify recovery:

```bash
curl -i http://localhost:8082/health
docker inspect --format='{{.State.Health.Status}}' lab16-app
```

## 11. Inspect Docker Logs

View application logs and follow new log entries:

```bash
docker logs lab16-app
docker logs --tail 20 lab16-app
docker logs -f lab16-app
```

Docker logs expose application output, startup messages, requests, and errors written to standard output and standard error.

## 12. Configure Log Rotation

Configure the json-file driver with a 10 MB maximum file size and up to 3 files:

```bash
docker rm -f lab16-app
docker run -d --name lab16-app -p 8082:5000 --log-driver=json-file --log-opt max-size=10m --log-opt max-file=3 lab16-healthcheck:v1
```

Inspect the logging configuration:

```bash
docker inspect --format='{{json .HostConfig.LogConfig}}' lab16-app
```

The logging configuration was inspected. A complete 10 MB rotation event was not stress-tested.

## 13. Docker Compose Integration

The Compose configuration builds the application image, publishes port 8083, configures a health check, and applies log rotation.

Start the Compose application:

```bash
docker compose up -d --build
docker compose ps
docker compose logs
```

Verify health, logging configuration, and the health endpoint:

```bash
docker inspect --format='{{.State.Health.Status}}' lab16-compose-app
docker inspect --format='{{json .HostConfig.LogConfig}}' lab16-compose-app
curl -i http://localhost:8083/health
```

The Compose application was verified as healthy, and its json-file logging configuration was inspected.

Stop the Compose application:

```bash
docker compose down
```

## 14. Verification Results

| Test | Result |
|---|---|
| Docker image build | Successful |
| Container startup | Successful |
| Main endpoint | HTTP 200 |
| Health endpoint | HTTP 200 |
| Unhealthy endpoint | HTTP 500 |
| Health failure simulation | Unhealthy state observed |
| Container recovery | Healthy state restored |
| Docker logs inspection | Successful |
| json-file logging configuration | Verified |
| Compose health check | Healthy |
| Compose logging configuration | Verified |

Note: Log rotation settings were inspected, but a complete rotation event was not stress-tested.

## 15. Troubleshooting

| Problem | Possible cause or solution |
|---|---|
| Container is unhealthy | Inspect health history and verify the health endpoint. |
| HTTP 500 from `/unhealthy` | This endpoint intentionally simulates an application error. |
| Port already in use | Stop the conflicting container or choose another host port. |
| Container exits | Inspect its logs using `docker logs`. |
| Compose service is unhealthy | Check the health check and application logs. |

Useful diagnostic commands:

```bash
docker ps -a
docker logs lab16-app
docker inspect lab16-app
docker compose ps
docker compose logs
```

## 16. Conclusion

This lab demonstrated how Docker health checks monitor application health independently of container runtime status. It also covered failure simulation, recovery, log inspection, log rotation configuration, and Docker Compose integration.

The exercises showed that a running container is not necessarily a healthy container, and that reliable container operations require both health monitoring and appropriate logging configuration.
