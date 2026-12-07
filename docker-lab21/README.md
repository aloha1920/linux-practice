# Lab 21: Docker Compose Networking & Service Discovery

## 1. Overview

This lab demonstrates Docker Compose networking and service discovery using two Flask containers.

The services `web1` and `web2` communicate through a shared Docker bridge network.

## 2. Objectives

- Create multiple services using Docker Compose.
- Configure a custom bridge network.
- Understand container-to-container communication.
- Test Docker DNS resolution.
- Understand service discovery using service names.

## 3. Project Structure

    docker-lab21/
    ├── app.py
    ├── requirements.txt
    ├── Dockerfile
    ├── compose.yaml
    └── README.md

## 4. Architecture

| Service | Container | Host Port | Container Port |
|---|---|---|---|
| web1 | lab21-web1 | 8091 | 5000 |
| web2 | lab21-web2 | 8092 | 5000 |

### Docker Network Configuration

- Network: docker-lab21_lab21-network
- Driver: bridge
- Subnet: 172.22.0.0/16
- Gateway: 172.22.0.1

### Container IP Addresses

| Container | IP Address |
|---|---|
| lab21-web1 | 172.22.0.3 |
| lab21-web2 | 172.22.0.2 |

## 5. Build and Start Containers

    docker compose up -d --build

## 6. Check Container Status

    docker compose ps

Both containers started successfully.

## 7. Test Flask Applications

### Test web1

    curl http://localhost:8091

### Test web2

    curl http://localhost:8092

Both applications returned successful JSON responses.

## 8. Inspect Docker Network

    docker network inspect docker-lab21_lab21-network

Both containers were connected to the same bridge network.

## 9. Test Service Discovery

From web1, access web2 using its service name:

    docker compose exec web1 python -c "import urllib.request; print(urllib.request.urlopen('http://web2:5000').read().decode())"

Expected result:

    {
      "container": "8d11e7fdeb48",
      "message": "Hello from Docker Lab 21!",
      "service": "web2"
    }

This confirms that web1 can communicate with web2 using Docker service discovery.

## 10. Test Docker DNS Resolution

    docker compose exec web1 python -c "import socket; print(socket.gethostbyname('web2'))"

Expected result:

    172.22.0.2

Docker DNS successfully resolved the service name web2.

## 11. View Container Logs

    docker compose logs --tail=20

Both Flask applications were running and responding to HTTP requests.

## 12. Results

All tests completed successfully:

- Docker images built successfully.
- Both containers started successfully.
- Both Flask applications responded to HTTP requests.
- Both containers joined the same bridge network.
- Docker DNS resolved the service name web2.
- Container-to-container communication worked successfully.

## 13. What I Learned

1. Docker Compose automatically creates and manages networks.
2. Containers connected to the same network can communicate.
3. Docker DNS provides service discovery.
4. Services can communicate using service names instead of fixed IP addresses.
5. Container IP addresses can change, so service names are more reliable.

## 14. Conclusion

Lab 21 successfully demonstrates Docker Compose Networking and Service Discovery using two Flask containers connected through a shared Docker bridge network.

**Status: COMPLETED**
