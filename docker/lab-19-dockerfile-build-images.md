# Docker Lab 19 — Dockerfile & Build Images

## 1. Introduction
This lab demonstrates how to create a custom Docker image using a Dockerfile.

## 2. Learning Objectives
- Understand Dockerfile instructions.
- Create a custom Docker image.
- Build an image using docker build.
- Run a container from a custom image.
- Test a web application inside a container.

## 3. Environment
- OS: Ubuntu on WSL2
- Docker Desktop
- Base image: nginx:alpine

## 4. Project Structure

    docker-lab19/
    ├── Dockerfile
    └── index.html

## 5. Dockerfile

    FROM nginx:alpine
    COPY index.html /usr/share/nginx/html/index.html
    EXPOSE 80
    CMD ["nginx", "-g", "daemon off;"]

## 6. Build Docker Image

    docker build -t my-nginx-lab19:v1 .

## 7. Run Container

    docker run -d --name lab19-web -p 8089:80 my-nginx-lab19:v1

## 8. Verify Container

    docker ps

## 9. Test Web Application

    curl http://localhost:8089

Expected result: Hello from My Docker Image!

## 10. Conclusion
Docker Lab 19 was completed successfully. A custom Nginx image was built using a Dockerfile, and the container was launched successfully. The web application was tested using curl.
