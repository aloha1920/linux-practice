# Docker

## Nampiharina / Efa natao

- Nametraka sy nampiasa Docker Desktop.
- Nampifandray Docker tamin'ny Ubuntu WSL.
- Nampiasa Docker Engine sy Docker contexts.
- Nandinika ny fifandraisan'ny Docker sy Minikube.

## Fanazaran-tena voamarina

| Lab | Lohahevitra | Sata |
|---|---|---|
| Lab 01 | Docker fundamentals | Efa voalaza fa vita |
| Lab 02 | Docker containers | Efa voalaza fa vita |
| Lab 04 | Docker practice | Efa voalaza fa vita |
| Lab 05 | Volumes & Data Persistence | Vita sy voasedra |
| Lab 06 | Docker Networks | Vita sy voasedra |
| Lab 07 | Docker Compose | Vita sy voasedra |
| Lab 08 | Dockerfile & Image Building | Vita sy voasedra |
| Lab 09 | Image Tagging & Docker Hub | Vita sy voasedra |
| Lab 10 | Image Cleanup & Container Cleanup | Vita sy voasedra |
| Lab 11 | Dockerfile Best Practices | Vita sy voasedra |
| Lab 12 | Docker Hub: Advanced Image Management | Vita sy voasedra |
| Lab 13 | Docker Compose Advanced | Vita sy voasedra |
| Lab 14 | Full Stack Application | Vita sy voasedra |
| Lab 15 | Docker Security & Secrets | Vita sy voasedra |
| Lab 16 | Health Checks & Logging | Vita sy voasedra; log rotation settings inspected, full 10 MB rotation event not stress-tested |

### Antontan-taratasy

- [Docker Lab 05 — Volumes & Data Persistence](lab-05-volumes-persistence.md)
- [Docker Lab 06 — Docker Networks](lab-06-docker-networks.md)
- [Docker Lab 07 — Docker Compose](lab-07-docker-compose.md)
- [Docker Lab 08 — Dockerfile & Image Building](lab-08-dockerfile-image-building.md)
- [Docker Lab 09 — Image Tagging & Docker Hub](lab-09-image-tagging-docker-hub.md)
- [Docker Lab 10 — Image Cleanup & Container Cleanup](lab-10-image-container-cleanup.md)
- [Docker Lab 11 — Dockerfile Best Practices](lab-11-dockerfile-best-practices.md)
- [Docker Lab 12 — Docker Hub: Advanced Image Management](lab-12-docker-hub-advanced-image-management.md)
- [Docker Lab 13 — Docker Compose Advanced](lab-13-docker-compose-advanced.md)
- [Docker Lab 14 — Full Stack Application](lab-14-full-stack-application.md)
- [Docker Lab 15 — Docker Security & Secrets](lab-15-docker-security-secrets.md)
- [Docker Lab 16 — Health Checks & Logging](lab-16-health-checks-logging.md)
- [Lab 16 Application and Compose Files](lab-16-health-checks-logging/)

## Mbola hatao

- Docker log rotation stress testing (generate enough logs to observe actual rotation)
- Docker Resource Limits
- Docker Build Optimization & Multi-stage Builds
- Docker in CI/CD Pipeline
- Docker Production Deployment

## Fanamarihana

Tao amin'ny Killercoda Docker Playground no nanaovana sy nanamarinana ny Lab 05. Ny Lab 06 hatramin'ny Lab 16 kosa dia natao tao amin'ny Linux environment misy Docker Engine.

Ny Docker named volume dia mitahiry angona na dia esorina aza ny container mampiasa azy.

Ny Lab 16 dia nampiasa Windows miaraka amin'ny Ubuntu WSL2, Docker Desktop 4.98.0, Docker Engine 29.9.2, Python 3.12 ary Flask 3.1.1. Ny log rotation configuration dia nampiasa max-size=10m sy max-file=3 ary nojerena, fa mbola tsy natao stress test ny rotation event manontolo.
