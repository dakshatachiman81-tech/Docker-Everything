# 🐳 Docker Networking

![Docker](https://img.shields.io/badge/Docker-Networking-2496ED?logo=docker&logoColor=white)
![Topic](https://img.shields.io/badge/Topic-Container%20Networking-orange)

## 1. What is Docker Networking?

Docker Networking allows Docker containers to communicate with each other, the host machine, and external networks.

It provides connectivity between containers and controls how applications communicate inside and outside the Docker environment.

## 2. Docker Networking Architecture

```mermaid
flowchart TB
    A[External Network / Internet] --> B[Host Machine]
    B --> C[Docker Engine]
    C --> D[Docker Network]

    D --> E[Container 1]
    D --> F[Container 2]
    D --> G[Container 3]

    E <-->|Communication| F
    F <-->|Communication| G

    style C fill:#2496ED,color:#fff
    style D fill:#E5F3FF,color:#000
    style E fill:#D5F5E3,color:#000
    style F fill:#D5F5E3,color:#000
    style G fill:#D5F5E3,color:#000
```

## 3. Types of Docker Networks

Docker provides different network drivers to control container communication.

### 1. Bridge Network

- Default network driver for standalone containers.
- Allows containers on the same bridge network to communicate.
- Provides isolation from other Docker networks.
- Supports port mapping to access container applications externally.

**Command:**

```bash
docker network create my-bridge
docker run -d --name app1 --network my-bridge nginx
docker run -d --name app2 --network my-bridge nginx
```

### 2. Host Network

- Shares the host machine's network namespace.
- Container uses the host's network interfaces directly.
- Port mapping is not required.
- Available on Linux with native host networking; Docker Desktop support has platform-specific requirements.

**Command:**

```bash
docker run -d --network host nginx
```

### 3. None Network

- Disables normal network connectivity for the container.
- Container does not get an external network connection.
- Useful when network isolation is required.

**Command:**

```bash
docker run -d --network none nginx
```

### 4. Overlay Network

- Connects containers running across multiple Docker hosts.
- Commonly used with Docker Swarm.
- Enables communication between services on different hosts.

**Command:**

```bash
docker network create -d overlay my-overlay
```

### 5. Macvlan Network

- Assigns a MAC address to a container.
- Makes containers appear as physical devices on the network.
- Useful when containers need direct access to a physical network.

**Command:**

```bash
docker network create -d macvlan my-macvlan
```

## 4. Docker Network Comparison

| Network Type | Purpose                                           |
| ------------ | ------------------------------------------------- |
| Bridge       | Communication between containers on the same host |
| Host         | Uses the host network namespace                   |
| None         | Disables normal container networking              |
| Overlay      | Communication across multiple Docker hosts        |
| Macvlan      | Gives containers their own MAC address            |

## 5. Docker Networking Commands

### 1. List All Networks

```bash
docker network ls
```

### 2. Create a Network

```bash
docker network create my-network
```

### 3. Inspect a Network

```bash
docker network inspect my-network
```

### 4. Connect a Container to a Network

```bash
docker network connect my-network container1
```

### 5. Disconnect a Container

```bash
docker network disconnect my-network container1
```

### 6. Remove a Network

```bash
docker network rm my-network
```

### 7. Remove All Unused Networks

```bash
docker network prune
```

### 8. Run a Container with a Specific Network

```bash
docker run -d --name myapp --network my-network nginx
```

## 6. Hands-on Practice: Container Communication

Let's create two containers and connect them using a custom bridge network.

### Step 1: Create a Custom Network

```bash
docker network create dev-network
```

### Step 2: Create First Container

```bash
docker run -dit --name container1 --network dev-network busybox
```

### Step 3: Create Second Container

```bash
docker run -dit --name container2 --network dev-network busybox
```

### Step 4: Check Running Containers

```bash
docker ps
```

### Step 5: Test Container Communication

Execute this command inside the first container:

```bash
docker exec container1 ping -c 4 container2
```

**Expected Result:** Container1 should successfully communicate with container2 using its container name.

### Step 6: Inspect Network

```bash
docker network inspect dev-network
```

You can see both containers connected to the same network.

## 7. Port Mapping in Docker

Port mapping allows external users to access applications running inside Docker containers.

**Syntax:**

```bash
docker run -d -p HOST_PORT:CONTAINER_PORT nginx
```

**Example:**

```bash
docker run -d -p 8080:80 nginx
```

| Port | Description                |
| ---- | -------------------------- |
| 8080 | Host machine port          |
| 80   | Container application port |

Access NGINX using:

```text
http://localhost:8080
```

## 8. Docker Networking Best Practices

- Use custom bridge networks instead of the default bridge for standalone application containers.
- Use meaningful network names.
- Avoid exposing unnecessary container ports.
- Use network isolation for different application environments.
- Use Docker DNS and container names instead of hardcoded IP addresses.
- Regularly inspect and remove unused networks.
- Use appropriate network drivers based on application requirements.

## 9. Important Docker Networking Commands

| Command                     | Description                     |
| --------------------------- | ------------------------------- |
| `docker network ls`         | List networks                   |
| `docker network create`     | Create a network                |
| `docker network inspect`    | View network details            |
| `docker network connect`    | Connect container to network    |
| `docker network disconnect` | Disconnect container            |
| `docker network rm`         | Remove a network                |
| `docker network prune`      | Remove unused networks          |
| `docker port`               | Display container port mappings |

## 10. Official Documentation

- [Docker Networking Overview](https://docs.docker.com/engine/network/)
- [Bridge Network](https://docs.docker.com/engine/network/drivers/bridge/)
- [Host Network](https://docs.docker.com/engine/network/drivers/host/)
- [Overlay Network](https://docs.docker.com/engine/network/drivers/overlay/)
- [Macvlan Network](https://docs.docker.com/engine/network/drivers/macvlan/)

---

<p align="center">
  <b>🐳 Connect Containers | Manage Networks | Understand Docker Networking</b>
</p>
