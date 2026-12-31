# 🐳 Docker Images

![Docker](https://img.shields.io/badge/Docker-Images-2496ED?logo=docker&logoColor=white)
![Topic](https://img.shields.io/badge/Topic-Image%20Management-orange)

## 1. Docker Image

A **Docker Image** is a read-only template used to create Docker Containers.

It contains everything required to run an application, such as:

- Application code
- Operating system libraries
- Runtime environment
- Dependencies
- Configuration files

Docker Images are built using a Dockerfile and can be stored in a Docker Registry such as Docker Hub or Amazon ECR.

## 2. Docker Image Architecture

```mermaid
flowchart TB
    A[Dockerfile] -->|Build| B[Docker Image]
    B -->|Run| C[Docker Container]
    B <-->|Pull / Push| D[Docker Registry]

    subgraph Image Layers
        E[Base Image Layer]
        F[Dependencies Layer]
        G[Application Code Layer]
        H[Configuration Layer]
    end

    B --- E
    B --- F
    B --- G
    B --- H

    style A fill:#2496ED,color:#fff
    style B fill:#2496ED,color:#fff
    style C fill:#D5F5E3,color:#000
    style D fill:#EADCF8,color:#000
```

## 3. Docker Image Layers

Docker Images are built using multiple read-only layers.

Each instruction in a Dockerfile can create a new image layer.

**Example:**

```dockerfile
FROM ubuntu:latest
RUN apt-get update
RUN apt-get install -y nginx
COPY index.html /var/www/html/
CMD ["nginx", "-g", "daemon off;"]
```

**Layers:**

| Layer              | Description                 |
| ------------------ | --------------------------- |
| Base Layer         | Ubuntu operating system     |
| Update Layer       | Updates package information |
| Installation Layer | Installs NGINX              |
| Application Layer  | Copies application files    |
| Container Startup  | Defines the startup command |

When a container runs, Docker adds a writable container layer on top of the read-only image layers.

## 4. Docker Image Commands

### 1. Pull an Image

Downloads an image from Docker Hub or another configured registry.

```bash
docker pull nginx
docker pull ubuntu
docker pull mysql
```

### 2. List Docker Images

Displays all locally available images.

```bash
docker images
```

### 3. Build a Docker Image

Builds an image using a Dockerfile.

```bash
docker build -t myapp:v1 .
```

### 4. Remove a Docker Image

Deletes an image from the local system.

```bash
docker rmi nginx
```

### 5. Inspect a Docker Image

Displays detailed information about an image.

```bash
docker inspect nginx
```

### 6. View Image History

Displays the layers and commands used to create an image.

```bash
docker history nginx
```

### 7. Tag a Docker Image

Creates another tag for an existing image.

```bash
docker tag myapp:v1 username/myapp:v1
```

### 8. Push an Image to Docker Hub

Uploads an image to Docker Hub.

```bash
docker login
docker push username/myapp:v1
```

### 9. Search Docker Images

Searches for images available on Docker Hub.

```bash
docker search nginx
```

### 10. Remove Unused Images

Removes unused images from the local system.

```bash
docker image prune
```

## 5. Docker Image Workflow

```mermaid
flowchart TD
    A[Create Dockerfile] --> B[Build Docker Image]
    B --> C[Test Image Locally]
    C --> D[Tag Image]
    D --> E[Login to Docker Hub]
    E --> F[Push Image to Registry]
    F --> G[Pull Image on Another Server]
    G --> H[Run Docker Container]

    style B fill:#2496ED,color:#fff
    style F fill:#D5F5E3,color:#000
    style H fill:#D5F5E3,color:#000
```

## 6. Docker Image vs Docker Container

| Docker Image                     | Docker Container                     |
| -------------------------------- | ------------------------------------ |
| Read-only template               | Running instance of an image         |
| Used to create containers        | Used to run applications             |
| Cannot run by itself             | Executes the application             |
| Created using a Dockerfile       | Created from an image                |
| Can be shared through registries | Can be started, stopped, and deleted |

## 7. Docker Image Best Practices

- Use official and trusted base images.
- Prefer specific image tags instead of `latest` for production.
- Keep images small and lightweight.
- Remove unnecessary dependencies.
- Use multi-stage builds when appropriate.
- Scan images for security vulnerabilities.
- Avoid storing passwords and secrets inside images.
- Regularly update base images.

## 8. Important Docker Image Commands

| Command              | Description          |
| -------------------- | -------------------- |
| `docker pull`        | Download an image    |
| `docker images`      | List local images    |
| `docker build`       | Build an image       |
| `docker rmi`         | Remove an image      |
| `docker inspect`     | View image details   |
| `docker history`     | View image layers    |
| `docker tag`         | Tag an image         |
| `docker push`        | Upload an image      |
| `docker search`      | Search Docker Hub    |
| `docker image prune` | Remove unused images |

## 9. Official Documentation

- [Docker Images](https://docs.docker.com/get-started/docker-concepts/building-images/)
- [Docker Image Commands](https://docs.docker.com/reference/cli/docker/image/)
- [Dockerfile Reference](https://docs.docker.com/reference/dockerfile/)
- [Docker Hub](https://hub.docker.com/)

---

<p align="center">
  <b>🐳 Build Images | Manage Images | Deploy Containers</b>
</p>
