# Lab 22 - Docker Container Resource Management

## Objective
Learn how to manage and monitor Docker container resources, especially CPU and memory limits.

## Environment
- Docker Desktop on Windows WSL2 Ubuntu
- Alpine Linux 3.25.0

## 1. Create a Test Container
```bash
docker run -d --name lab22-test alpine sh -c "while true; do sleep 3600; done"
```

## 2. Configure Memory Limit
```bash
docker run -d --name lab22-test --memory=128m alpine sh -c "while true; do sleep 3600; done"
```

## 3. Configure CPU Limit
```bash
docker update --cpus="0.5" lab22-test
```

## 4. Verify Resource Limits
```bash
docker inspect lab22-test --format='Memory={{.HostConfig.Memory}} | NanoCPUs={{.HostConfig.NanoCpus}}'
```

Expected values:
- Memory: 134217728 bytes (128 MiB)
- NanoCPUs: 500000000 (0.5 CPU)

## 5. Monitor Resource Usage
```bash
docker stats --no-stream lab22-test
```

Observed during CPU test:
- CPU: 49.60%
- Memory: 960 KiB / 128 MiB

## 6. CPU Test
```bash
docker exec -d lab22-test sh -c "yes > /dev/null & sleep 10; kill $!"
```

The `yes` process was stopped manually after the test.

## 7. Verify Container Status
```bash
docker inspect lab22-test --format='Status={{.State.Status}} | Running={{.State.Running}}'
```

Result:
- Status: running
- Running: true

## What I Learned
- Set container memory limits.
- Set container CPU limits.
- Inspect Docker resource configuration.
- Monitor CPU and memory usage with `docker stats`.
- Observe and stop a CPU-intensive process.

## Conclusion
Successfully configured and monitored a Docker container with a 128 MiB memory limit and a 0.5 CPU limit.
