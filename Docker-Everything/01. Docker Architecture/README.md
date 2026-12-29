# Docker Architecture

\

## 1. Introduction

Docker uses a **Client-Server Architecture** to build, run, and manage containers.

Docker consists of three major components:

- **Docker Client:** Sends commands to the Docker Daemon.
- **Docker Daemon:** Builds, manages, and runs Docker objects.
- **Docker Registry:** Stores and distributes Docker images.

## 2. Docker Architecture Diagram

```mermaid
flowchart TB
    subgraph Client["Docker Client"]
        CLI["Docker CLI"]
        API["Docker REST API"]
    end

    subgraph Host["Docker Host"]
        D["Docker Daemon (dockerd)"]

        subgraph Objects["Docker Objects"]
            IMG["Images"]
            CONT["Containers"]
            NET["Networks"]
            VOL["Volumes"]
        end

        D --> IMG
        D --> CONT
        D --> NET
        D --> VOL
    end

    subgraph Registry["Docker Registry"]
        HUB["Docker Hub"]
        PRIVATE["Private Registry"]
    end

    CLI --> API
    API <-->|REST API| D
    D <-->|Pull / Push Images| HUB
    D <-->|Pull / Push Images| PRIVATE
```

## 3. Main Components of Docker Architecture

### 3.1 Docker Client

The Docker Client is the command-line interface (CLI) used to interact with Docker.

**Responsibilities:**

- Sends commands to Docker Daemon.
- Communicates through the Docker REST API.
- Manages containers, images, networks, and volumes.

**Example:**

```bash
docker run nginx
docker ps
docker images
docker stop container_id
```

### 3.2 Docker Daemon (dockerd)

The Docker Daemon is a background service responsible for managing Docker objects.

**Responsibilities:**

- Builds Docker images.
- Creates and manages containers.
- Manages Docker networks and volumes.
- Communicates with Docker registries.
- Handles container lifecycle operations.

### 3.3 Docker REST API

The REST API provides an interface between the Docker Client and Docker Daemon.

**Responsibilities:**

- Accepts API requests.
- Sends instructions to the Docker Daemon.
- Enables programmatic interaction with Docker.

### 3.4 Docker Registry

A Docker Registry stores and distributes Docker images.

**Types:**

- Docker Hub – Public Docker image registry.
- Private Registry – Stores organization-specific images.
- Amazon ECR – AWS-managed container image registry.

## 4. Docker Objects

| Component  | Description                                    |
| ---------- | ---------------------------------------------- |
| Images     | Read-only templates used to create containers. |
| Containers | Running or stopped instances of images.        |
| Volumes    | Persistent storage for container data.         |
| Networks   | Enable communication between containers.       |

## 5. How Docker Works

1. Developer executes a Docker command using Docker CLI.
2. Docker Client sends the request through the REST API.
3. Docker Daemon receives and processes the request.
4. Daemon checks whether the required image exists locally.
5. If unavailable, Docker pulls the image from a registry.
6. Docker creates and starts the container.
7. The application runs inside the container.

## 6. Docker Architecture Workflow

```mermaid
sequenceDiagram
    participant U as Developer
    participant C as Docker CLI
    participant D as Docker Daemon
    participant R as Docker Registry
    participant CO as Container

    U->>C: docker run nginx
    C->>D: API Request
    D->>D: Check local image
    D->>R: Pull image if unavailable
    R-->>D: Return image
    D->>CO: Create and start container
    CO-->>U: Application running
```

## 7. Docker Architecture vs Traditional Architecture

| Traditional Architecture                    | Docker Architecture                  |
| ------------------------------------------- | ------------------------------------ |
| Applications run directly on OS or VMs.     | Applications run inside containers.  |
| Higher resource overhead with separate VMs. | Lightweight container isolation.     |
| Dependencies managed separately.            | Dependencies packaged into images.   |
| Deployment can be inconsistent.             | Consistent application environments. |

## 8. Advantages of Docker Architecture

- Lightweight and portable containers.
- Faster application deployment.
- Consistent development and production environments.
- Efficient resource utilization.
- Application isolation.
- Easy integration with CI/CD pipelines.
- Supports microservices architecture.
- Scalable container-based deployments.

## 9. Important Docker Commands

| Command                   | Purpose                             |
| ------------------------- | ----------------------------------- |
| `docker version`          | Displays Docker version.            |
| `docker info`             | Displays Docker system information. |
| `docker images`           | Lists available images.             |
| `docker ps`               | Lists running containers.           |
| `docker pull nginx`       | Downloads an image.                 |
| `docker run nginx`        | Creates and starts a container.     |
| `docker stop <container>` | Stops a container.                  |
| `docker logs <container>` | Displays container logs.            |

## 10. Real-World DevOps Use Case

In a DevOps environment, Docker architecture supports application deployment through CI/CD pipelines.

**Example workflow:**

Developer → GitHub → CI/CD Pipeline → Docker Build → Docker Image → Amazon ECR → Kubernetes (EKS) → Application Deployment.

## 11. Official Documentation

- [Docker Architecture](https://docs.docker.com/get-started/docker-overview/)
- [Docker Engine](https://docs.docker.com/engine/)
- [Docker CLI Reference](https://docs.docker.com/reference/cli/docker/)
- [Docker Hub](https://hub.docker.com/)

---

\<p align="center"> \<b>Learn • Build • Containerize • Deploy\</b>\<br> Docker Architecture | DevOps Learning Repository \</p>
