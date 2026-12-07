# Docker Lab 18 — Docker Networking

## 1. Introduction

This lab explores Docker networking, custom bridge networks, container communication, Docker DNS, HTTP communication, Docker Compose networking, and network isolation.

## 2. Learning Objectives

1. List and inspect Docker networks.
2. Create a custom bridge network.
3. Connect containers to a network.
4. Test communication using container names.
5. Test HTTP communication.
6. Configure Docker Compose networking.
7. Understand network isolation.

## 3. Environment

| Component | Configuration |
|---|---|
| Operating System | Ubuntu WSL2 |
| Docker Desktop | 4.98.0 |
| Docker Engine | 29.9.2 |
| Docker CLI | 29.9.2 |
| Test image | Alpine Linux |

## 4. Create a Custom Bridge Network

Commands: `docker network create lab18-network`, `docker network ls`, `docker network inspect lab18-network`.

Network configuration:
- Driver: bridge
- Subnet: 172.22.0.0/16
- Gateway: 172.22.0.1

## 5. Create and Connect Containers

Created two Alpine containers:
- lab18-container1
- lab18-container2

Both containers were connected to lab18-network.

## 6. Test Container-to-Container Communication

Installed iputils in container1 and executed `ping -c 4 lab18-container2`.

Result:
- 4 packets transmitted
- 4 packets received
- 0% packet loss

Docker DNS successfully resolved the container name to 172.22.0.3.

## 7. Test HTTP Communication

Installed Python 3 in container2 and started an HTTP server on port 8000.

Installed curl in container1 and requested `http://lab18-container2:8000`.

Expected response: `Hello from Docker Lab 18`.

HTTP communication was successful.

## 8. Inspect Network Connections

Verified network membership and container IP addresses using Docker inspect.

| Container | IP Address |
|---|---|
| lab18-container1 | 172.22.0.2 |
| lab18-container2 | 172.22.0.3 |

Gateway: 172.22.0.1.

## 9. Docker Compose Networking

Created a Compose configuration with two services:
- web: Alpine container running a Python HTTP server on port 8000.
- client: Alpine container used to test HTTP communication.

The Compose network was created automatically.

The web service published port 8000 as host port 8085.

Both containers started successfully.

## 10. Test Compose HTTP Communication

From the client container, requested `http://web:8000`.

From the host, requested `http://localhost:8085`.

Both tests returned:

`Hello from Compose Networking`

This verified service-name DNS resolution and published port access.

## 11. Network Isolation Test

Created lab18-isolated without connecting it to lab18-network.

Attempted to ping lab18-container1 by name.

Result: `ping: bad address 'lab18-container1'`.

This confirmed that the isolated container could not resolve the container name through the custom network DNS.

## 12. Cleanup

Removed the test containers, Compose services, and custom network.

Verified that no lab18 containers remained and that the Lab 16 and Lab 17 networks were not removed.

## 13. Key Concepts

- Bridge network: Connects containers on a Docker-managed network.
- Docker DNS: Resolves container and service names within a user-defined network.
- Port publishing: Makes a container service accessible through a host port.
- Network isolation: Containers on separate networks do not automatically share network-name resolution.
- Compose network: Docker Compose automatically creates a network for project services.

## 14. Conclusion

This lab demonstrated custom bridge networking, container-to-container communication, Docker DNS, HTTP communication, Docker Compose networking, and network isolation.

All networking tests completed successfully, and the lab resources were cleaned up afterward.
