# 🐳 Multi-Stage Docker Builds

![Docker](https://img.shields.io/badge/Docker-Multi--Stage%20Builds-2496ED?style=for-the-badge&logo=docker&logoColor=white)

## 📌 Overview

Multi-Stage Docker Builds is a Docker technique that uses multiple `FROM` instructions in a single Dockerfile to create optimized, lightweight, and production-ready Docker images.

It separates the application build environment from the production runtime environment. Build tools, dependencies, and temporary files remain in the builder stage, while only the required application artifacts are copied into the final image.

**Key Benefits:**

- Reduces Docker image size.
- Improves container security.
- Removes unnecessary build dependencies.
- Creates optimized production images.
- Simplifies Dockerfile management.
- Improves deployment efficiency.

---

## 🏗️ Architecture

### Multi-Stage Docker Build Workflow

```mermaid
flowchart TD
    A[Application Source Code] --> B[Stage 1: Builder]
    B --> C[Install Dependencies]
    C --> D[Build Application]
    D --> E[Generate Build Artifacts]
    E --> F[Stage 2: Production]
    F --> G[Minimal Base Image]
    G --> H[Copy Artifacts from Builder]
    H --> I[Final Docker Image]
    I --> J[Run Docker Container]
    J --> K[Access Application]

    style B fill:#2496ED,color:#fff
    style F fill:#2496ED,color:#fff
    style I fill:#2E8B57,color:#fff
```

### Build Process

| Stage                | Description                                              |
| -------------------- | -------------------------------------------------------- |
| Stage 1 – Builder    | Installs dependencies and builds the application.        |
| Stage 2 – Production | Uses a lightweight runtime image.                        |
| COPY --from          | Copies required build artifacts from the builder stage.  |
| Final Image          | Contains only the files required to run the application. |

---

## 📁 Project Structure

```text
Multi-Stage-Docker-Build/
│
├── Dockerfile
├── package.json
├── package-lock.json
├── index.html
│
└── src/
    └── main.js
```

---

## ⚙️ Technologies Used

| Technology   | Purpose                          |
| ------------ | -------------------------------- |
| Docker       | Containerization                 |
| Node.js      | Application build environment    |
| NPM          | Dependency management            |
| Vite         | Frontend application build       |
| Nginx        | Production web server            |
| Alpine Linux | Lightweight container base image |

---

## 🐳 Dockerfile Implementation

### Stage 1: Builder

```dockerfile
FROM node:22-alpine AS builder

WORKDIR /app

COPY package*.json ./

RUN npm install

COPY . .

RUN npm run build
```

**Explanation:**

- `FROM node:22-alpine AS builder` – Creates the builder stage.
- `WORKDIR /app` – Sets the working directory.
- `COPY package*.json ./` – Copies dependency files.
- `RUN npm install` – Installs application dependencies.
- `COPY . .` – Copies application source code.
- `RUN npm run build` – Generates production build artifacts.

### Stage 2: Production

```dockerfile
FROM nginx:alpine

COPY --from=builder /app/dist /usr/share/nginx/html

EXPOSE 80

CMD ["nginx", "-g", "daemon off;"]
```

**Explanation:**

- `FROM nginx:alpine` – Creates a lightweight production environment.
- `COPY --from=builder` – Copies build artifacts from Stage 1.
- `EXPOSE 80` – Documents the application port.
- `CMD` – Starts the Nginx web server.

---

## 🚀 Implementation Steps

### Step 1: Build Docker Image

```bash
docker build -t multi-stage-app:v1 .
```

### Step 2: Verify Docker Image

```bash
docker images
```

### Step 3: Run Docker Container

```bash
docker run -d -p 8080:80 --name multi-stage-container multi-stage-app:v1
```

### Step 4: Check Running Containers

```bash
docker ps
```

### Step 5: Access Application

Open the browser:

```text
http://localhost:8080
```

Expected output:

**Hello Docker Multi-Stage Build!**

Application deployed successfully.

### Step 6: Check Container Logs

```bash
docker logs multi-stage-container
```

### Step 7: Stop Container

```bash
docker stop multi-stage-container
```

### Step 8: Remove Container

```bash
docker rm multi-stage-container
```

---

## 🔍 Important Docker Commands

| Command                           | Description             |
| --------------------------------- | ----------------------- |
| `docker build -t app:v1 .`        | Build Docker image      |
| `docker images`                   | List Docker images      |
| `docker run -d -p 8080:80 app:v1` | Run container           |
| `docker ps`                       | List running containers |
| `docker ps -a`                    | List all containers     |
| `docker logs container-name`      | View container logs     |
| `docker stop container-name`      | Stop container          |
| `docker rm container-name`        | Remove container        |
| `docker rmi app:v1`               | Remove image            |

---

## 🔑 Important Multi-Stage Build Concepts

### 1. Multiple FROM Instructions

Each `FROM` instruction starts a new build stage.

```dockerfile
FROM node:22-alpine AS builder

FROM nginx:alpine AS production
```

### 2. Named Build Stages

Use `AS` to assign names to build stages.

```dockerfile
FROM node:22-alpine AS builder
```

### 3. Copy Files Between Stages

Use `COPY --from` to transfer files from one stage to another.

```dockerfile
COPY --from=builder /app/dist /usr/share/nginx/html
```

### 4. Build a Specific Stage

Use the `--target` option to build a particular stage.

```bash
docker build --target builder -t my-builder .
```

```bash
docker build --target production -t my-production .
```

---

## 📊 Single-Stage vs Multi-Stage Docker Build

| Single-Stage Build                     | Multi-Stage Build                           |
| -------------------------------------- | ------------------------------------------- |
| Uses one build stage                   | Uses multiple build stages                  |
| Build dependencies remain in the image | Unnecessary build dependencies are excluded |
| Usually larger final image             | Often smaller final image                   |
| Larger attack surface                  | Reduced attack surface                      |
| Less separation of concerns            | Separates build and runtime environments    |

---

## 🔐 Docker Best Practices

- Use lightweight base images where appropriate.
- Separate build and production environments.
- Copy only required artifacts into the final image.
- Use `.dockerignore` to exclude unnecessary files.
- Avoid storing credentials and secrets inside Docker images.
- Use specific image tags instead of `latest` for production.
- Run containers as non-root users wherever practical.
- Regularly scan images for security vulnerabilities.

---

## 🏢 Real-World DevOps Use Cases

| Application | Builder Image  | Production Image |
| ----------- | -------------- | ---------------- |
| React       | Node.js        | Nginx            |
| Angular     | Node.js        | Nginx            |
| Java        | Maven / Gradle | JRE              |
| Go          | Golang         | Minimal runtime  |
| Node.js     | Node.js        | Node.js runtime  |
| Python      | Python         | Python runtime   |

---

## 🎯 Key Learnings

Through this project, I learned:

- How multi-stage Docker builds work.
- How to separate build and runtime environments.
- How to use multiple `FROM` instructions.
- How to name and select build stages.
- How to transfer files using `COPY --from`.
- How to create lightweight production images.
- How to deploy a containerized application using Docker and Nginx.

---

## 📚 Official Documentation

- [Docker Multi-Stage Builds](https://docs.docker.com/build/building/multi-stage/)
- [Dockerfile Reference](https://docs.docker.com/reference/dockerfile/)
- [Docker Build Best Practices](https://docs.docker.com/build/building/best-practices/)
- [Docker Documentation](https://docs.docker.com/)

---

<p align="center">
  <b>Learn • Build • Optimize • Deploy</b>
  <br/>
  <i>Hands-on Docker & DevOps Learning Project</i>
</p>
