# 🐳 Docker Volumes and Storage

![Docker](https://img.shields.io/badge/Docker-Volumes-2496ED?style=for-the-badge&logo=docker&logoColor=white)

## 📌 Overview

Docker Storage allows containers to store and manage data beyond their lifecycle. By default, data written inside a container's writable layer is temporary and can be lost when the container is removed.

Docker provides different storage mechanisms to persist, share, and manage application data.

### Why Docker Storage?

- Persist data even after container removal.
- Share data between multiple containers.
- Separate application data from container images.
- Simplify database storage management.
- Improve data backup and recovery.
- Manage storage efficiently across container environments.

---

## 1. Docker Storage Architecture

Docker uses a layered filesystem to manage container data.

### Architecture Diagram

```mermaid
flowchart TB
    A[Docker Host]
    A --> B[Docker Image]
    B --> C[Container Writable Layer]
    A --> D[Docker Storage]

    D --> E[Volumes]
    D --> F[Bind Mounts]
    D --> G[tmpfs Mounts]

    E --> H[Docker Managed Storage]
    F --> I[Host Directory]
    G --> J[Host Memory]

    C --> K[Container Application]
    K --> E
```

### Docker Storage Types

| Storage Type   | Description                | Data Persistence           |
| -------------- | -------------------------- | -------------------------- |
| Volumes        | Managed by Docker          | Yes                        |
| Bind Mounts    | Uses host filesystem paths | Yes                        |
| tmpfs Mounts   | Stores data in memory      | No                         |
| Writable Layer | Container-specific storage | No, removed with container |

---

## 2. Docker Volumes

A Docker Volume is a storage mechanism managed by Docker. It allows containers to store data independently of their lifecycle.

### How Docker Volumes Work

```mermaid
flowchart LR
    A[Docker Host] --> B[Docker Volume]
    B --> C[Container 1]
    B --> D[Container 2]
    C --> E[Application Data]
    D --> E
```

### Create a Docker Volume

```bash
docker volume create my-volume
```

### List Docker Volumes

```bash
docker volume ls
```

### Inspect a Volume

```bash
docker volume inspect my-volume
```

### Run a Container with a Volume

```bash
docker run -d \
  --name my-container \
  -v my-volume:/app/data \
  nginx
```

### Verify Volume Mount

```bash
docker inspect my-container
```

### Check Volume Data Location

```bash
docker volume inspect my-volume
```

On Linux with the default local driver, Docker typically stores volume data under:/var/lib/docker/volumes/

````

### Remove a Volume
docker volume rm my-volume
---

## 3. Bind Mounts

Bind Mounts allow you to connect a specific directory or file from the Docker host to a container.

### Architecture

```mermaid
flowchart LR
    A[Docker Host]
    A --> B[Host Directory]
    B --> C[Bind Mount]
    C --> D[Docker Container]
    D --> E[Application]
````

### Create a Bind Mount

```bash
docker run -d \
  --name nginx-bind \
  -p 8080:80 \
  --mount type=bind,source=/host/data,target=/usr/share/nginx/html \
  nginx
```

For Windows PowerShell:

```powershell
docker run -d `
  --name nginx-bind `
  -p 8080:80 `
  --mount type=bind,source="C:\docker\data",target=/usr/share/nginx/html `
  nginx
```

### Verify Bind Mount

```bash
docker inspect nginx-bind
```

### Use Cases

- Application development.
- Sharing configuration files.
- Accessing host files inside containers.
- Live code changes during development.

---

## 4. tmpfs Mounts

A tmpfs mount stores data in memory instead of persistent disk storage.

### Architecture

```mermaid
flowchart TB
    A[Docker Host]
    A --> B[Memory]
    B --> C[tmpfs Mount]
    C --> D[Docker Container]
    D --> E[Temporary Application Data]
```

### Create a tmpfs Mount

```bash
docker run -d \
  --name tmpfs-container \
  --mount type=tmpfs,destination=/app/temp \
  nginx
```

### Verify Mount

```bash
docker inspect tmpfs-container
```

### Characteristics

- Stores data in memory.
- Faster access for temporary files.
- Data disappears when the container stops.
- Useful for temporary sensitive information.
- Not suitable for permanent storage.

---

## 5. Docker Storage Drivers

Docker Storage Drivers manage how container images and writable layers are stored.

### Common Storage Drivers

| Storage Driver | Description                                                    |
| -------------- | -------------------------------------------------------------- |
| Overlay2       | Uses layered filesystem storage; common in Linux installations |
| OverlayFS      | Linux union filesystem technology                              |
| Btrfs          | Copy-on-write                                                  |
