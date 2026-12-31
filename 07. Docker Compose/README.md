# 🐳 Docker Compose

![Docker](https://img.shields.io/badge/Docker-Compose-2496ED?style=for-the-badge&logo=docker&logoColor=white)

## 📌 Overview

Docker Compose is a tool used to define, configure, and manage multi-container Docker applications using a single YAML configuration file called `compose.yaml` or `docker-compose.yml`.

Instead of creating and managing multiple containers individually, Docker Compose allows you to define all application services, networks, volumes, ports, and environment variables in one configuration file.

### Why Docker Compose?

- Manage multiple containers using a single YAML file.
- Run multi-container applications easily.
- Configure application services and dependencies.
- Create and manage Docker networks.
- Configure persistent storage using volumes.
- Simplify application deployment and development.
- Start and stop multiple services with a single command.

---

## 1. Docker Compose Architecture

Docker Compose manages multiple containers that work together as a single application.

### Architecture Diagram

```mermaid
flowchart TB
    A[Docker Compose]
    A --> B[compose.yaml]
    B --> C[Web Application]
    B --> D[Database]
    B --> E[Cache]

    C --> F[Docker Container 1]
    D --> G[Docker Container 2]
    E --> H[Docker Container 3]

    F --> I[Docker Network]
    G --> I
    H --> I

    G --> J[Docker Volume]
```

### Main Components

| Component             | Description                            |
| --------------------- | -------------------------------------- |
| Compose YAML          | Defines application configuration      |
| Services              | Defines containers and their settings  |
| Networks              | Enables communication between services |
| Volumes               | Provides persistent data storage       |
| Images                | Specifies container images             |
| Environment Variables | Configures application settings        |
| Ports                 | Maps container ports to host ports     |
| Depends On            | Defines service startup dependencies   |

---

## 2. Docker Compose Installation

Docker Compose is included as a plugin in Docker Desktop.

### Check Docker Version

```bash
docker --version
```

### Check Docker Compose Version

```bash
docker compose version
```

### Verify Docker Installation

```bash
docker info
```

**Note:** On Windows, Docker Desktop includes Docker Compose V2. On Linux, install the Docker Compose plugin if it is not already available.

---

## 3. Docker Compose YAML File

Docker Compose uses YAML to define and configure application services.

### Basic YAML Structure

```yaml
services:
  web:
    image: nginx
    ports:
      - "8080:80"

  database:
    image: mysql:8.0
    environment:
      MYSQL_ROOT_PASSWORD: example
```

### Important YAML Elements

| Element        | Description                          |
| -------------- | ------------------------------------ |
| services       | Defines application containers       |
| image          | Specifies the Docker image           |
| build          | Builds an image using a Dockerfile   |
| container_name | Assigns a custom container name      |
| ports          | Maps host and container ports        |
| environment    | Defines environment variables        |
| volumes        | Mounts persistent storage            |
| networks       | Connects containers to networks      |
| depends_on     | Defines service startup dependencies |
| restart        | Defines container restart behavior   |

---

## 4. Docker Compose Basic Commands

### Start Containers

```bash
docker compose up
```

### Start Containers in Background

```bash
docker compose up -d
```

### List Running Services

```bash
docker compose ps
```

### View Container Logs

```bash
docker compose logs
```

### Follow Logs in Real Time

```bash
docker compose logs -f
```

### Stop Services

```bash
docker compose stop
```

### Stop and Remove Containers

```bash
docker compose down
```

### Pull Images

```bash
docker compose pull
```

### Build Services

```bash
docker compose build
```

### Restart Services

```bash
docker compose restart
```

### View Compose Configuration

```bash
docker compose config
```

---

## 5. Docker Compose Networking

Docker Compose automatically creates a default network for an application.

Containers can communicate with each other using their service names.

### Architecture

```mermaid
flowchart LR
    A[Docker Compose Network]
    A --> B[Web Service]
    A --> C[MySQL Service]
    A --> D[Redis Service]

    B <--> C
    B <--> D
```

### Example

```yaml
services:
  web:
    image: nginx
    ports:
      - "8080:80"

  database:
    image: mysql:8.0
    environment:
      MYSQL_ROOT_PASSWORD: example
```

The web container can communicate with the database using:

```text
database:3306
```

**Important:** Use the Compose service name for internal container communication instead of `localhost`.

---

## 6. Docker Compose Volumes

Docker Compose supports named volumes and bind mounts.

### Named Volume Example

```yaml
services:
  database:
    image: mysql:8.0
    volumes:
      - mysql-data:/var/lib/mysql

volumes:
  mysql-data:
```

### Bind Mount Example

```yaml
services:
  web:
    image: nginx
    volumes:
      - ./website:/usr/share/nginx/html
```

### Volume Commands

```bash
docker compose down
```

```bash
docker volume ls
```

```bash
docker volume inspect mysql-data
```

**Note:** `docker compose down` preserves named volumes by default. Use `docker compose down -v` only when you intentionally want to delete the project's associated volumes and their data.

---

## 7. Docker Compose vs Docker

| Feature            | Docker                          | Docker Compose                            |
| ------------------ | ------------------------------- | ----------------------------------------- |
| Purpose            | Container management platform   | Multi-container application orchestration |
| Configuration      | CLI commands                    | YAML configuration                        |
| Container Creation | Individual commands             | Multiple services together                |
| Networking         | Manual configuration possible   | Creates project networks automatically    |
| Volumes            | Managed through Docker commands | Defined in YAML                           |
| Best Use Case      | Managing individual containers  | Managing multi-container applications     |

---

## 8. Docker Compose Best Practices

1. Use `compose.yaml` to define application services.
2. Use named volumes for persistent database storage.
3. Use environment variables for application configuration.
4. Never commit production passwords or secrets to GitHub.
5. Use specific image versions instead of relying on `latest`.
6. Configure restart policies for important services.
7. Use health checks to monitor service readiness.
8. Use service names for internal container communication.
9. Separate development and production configurations where necessary.
10. Use `.env` files for non-sensitive configuration.
11. Review container logs when troubleshooting.
12. Use Docker networks to isolate application services.

---

## 9. Troubleshooting Docker Compose

| Issue                      | Possible Cause                    | Solution                           |
| -------------------------- | --------------------------------- | ---------------------------------- |
| Container not starting     | Invalid YAML or configuration     | Run `docker compose config`        |
| Port already allocated     | Another application uses the port | Change the host port               |
| Image not found            | Incorrect image name or tag       | Verify image configuration         |
| Database connection failed | Incorrect hostname or credentials | Check service name and credentials |
| Data lost                  | Volume configuration missing      | Configure a named volume           |
| Service unhealthy          | Health check failing              | Inspect service logs               |
| Build failed               | Dockerfile or dependency issue    | Check build output                 |

### Useful Troubleshooting Commands

```bash
docker compose config
```

```bash
docker compose ps -a
```

```bash
docker compose logs -f
```

```bash
docker compose restart
```

```bash
docker compose down
```

```bash
docker system df
```

---

## 10. Official Docker Documentation

- [Docker Compose Overview](https://docs.docker.com/compose/)
- [Compose File Reference](https://docs.docker.com/reference/compose-file/)
- [Docker Compose Networking](https://docs.docker.com/compose/how-tos/networking/)
- [Docker Compose Volumes](https://docs.docker.com/engine/storage/volumes/)
- [Docker Compose CLI Reference](https://docs.docker.com/reference/cli/docker/compose/)

---

<p align="center">
  <b>🐳 Learn Docker | Practice Docker | Master DevOps</b>
</p>
