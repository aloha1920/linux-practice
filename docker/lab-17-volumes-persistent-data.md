# Docker Lab 17 — Volumes & Persistent Data

## 1. Introduction

This lab explores Docker data persistence using named volumes, bind mounts, backup and restore operations, and Docker Compose volumes.

The objective is to understand how container data can survive container removal and recreation.

## 2. Learning Objectives

By completing this lab, we learned how to:

1. Create and inspect Docker volumes.
2. Mount named volumes into containers.
3. Verify data persistence after container removal.
4. Configure bind mounts between host and container.
5. Exchange files between host and container.
6. Back up and restore Docker volumes.
7. Configure volumes using Docker Compose.
8. Verify persistence across Compose container recreation.

## 3. Environment

| Component | Configuration |
|---|---|
| Operating System | Ubuntu WSL2 |
| Docker Desktop | 4.98.0 |
| Docker Engine | 29.9.2 |
| Docker CLI | 29.9.2 |
| Test image | Alpine Linux |

## 4. Project Structure

```text
docker-lab17/
├── compose.yaml
├── host-data/
│   ├── host.txt
│   └── container.txt
└── lab17-volume-backup.tar.gz
```

## 5. Create a Named Volume

```bash
docker volume create lab17-data
docker volume ls
docker volume inspect lab17-data
docker run -it --name lab17-writer -v lab17-data:/data alpine sh
```

## 6. Write Data into the Volume

```bash
echo "Docker Lab 17 - Persistent Data" > /data/test.txt
cat /data/test.txt
exit
```

## 7. Verify Data Persistence

```bash
docker rm lab17-writer
docker run --rm -v lab17-data:/data alpine cat /data/test.txt
```

Expected output:

```text
Docker Lab 17 - Persistent Data
```
```

## 8. Configure Bind Mounts

```bash
mkdir -p ~/docker-lab17/host-data
echo "Docker Lab 17 - Bind Mount Data" > ~/docker-lab17/host-data/host.txt
docker run --rm -v ~/docker-lab17/host-data:/data alpine cat /data/host.txt
docker run --rm -v ~/docker-lab17/host-data:/data alpine sh -c 'echo "Written from container" > /data/container.txt'
cat ~/docker-lab17/host-data/container.txt
```

## 9. Back Up a Volume

```bash
docker run --rm -v lab17-data:/source -v ~/docker-lab17:/backup alpine tar czf /backup/lab17-volume-backup.tar.gz -C /source .
ls -lh ~/docker-lab17/lab17-volume-backup.tar.gz
```

## 10. Restore a Volume

```bash
docker volume create lab17-restore
docker run --rm -v lab17-restore:/restore -v ~/docker-lab17:/backup alpine tar xzf /backup/lab17-volume-backup.tar.gz -C /restore
docker run --rm -v lab17-restore:/data alpine cat /data/test.txt
```

Expected output:

```text
Docker Lab 17 - Persistent Data
```
```

## 11. Docker Compose Volumes

The `compose.yaml` configuration:

```yaml
services:
  app:
    image: alpine
    container_name: lab17-compose-app
    command: sh -c "while true; do sleep 3600; done"
    volumes:
      - lab17-compose-data:/data

volumes:
  lab17-compose-data:
```

Start the service and inspect it:

```bash
docker compose up -d
docker compose ps
docker volume ls
```

Write and read data:

```bash
docker exec lab17-compose-app sh -c 'echo "Compose Persistent Data" > /data/compose.txt'
docker exec lab17-compose-app cat /data/compose.txt
```

Recreate the container and verify persistence:

```bash
docker compose down
docker compose up -d
docker exec lab17-compose-app cat /data/compose.txt
```

Expected output:

```text
Compose Persistent Data
```
```


## 12. Verification Results
- Named volume retained data after the original container was removed.
- Bind mounts allowed data exchange between host and container.
- Volume backup and restore completed successfully.
- Docker Compose volume retained data after container recreation.
## 13. Key Concepts
- Named volume: Docker-managed storage that exists independently of a container.
- Bind mount: Maps a host directory or file into a container.
- Persistence: Data remains available beyond the lifetime of a container.
- Backup and restore: Volume data can be archived and restored into another volume.
- Compose volume: A volume declared in a Compose file and managed by Docker Compose.
## 14. Conclusion
This lab demonstrated how Docker volumes and bind mounts provide persistent storage for containers. It also covered volume backup and restore, and confirmed that Docker Compose volumes preserve data when containers are recreated.
