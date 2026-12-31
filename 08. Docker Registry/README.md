# 🐳 Docker Registry

![Docker](https://img.shields.io/badge/Docker-Registry-2496ED?style=for-the-badge&logo=docker&logoColor=white)

## 1. What is Docker Registry?

A **Docker Registry** is a storage and distribution system used to store, manage, and distribute Docker images.

It allows developers to upload (push) Docker images and download (pull) images whenever required.

Docker Registry helps teams share application images across development, testing, and production environments.

**Example:** Docker Hub is a public Docker Registry where developers can store and share Docker images.

## 2. Docker Registry Architecture

```mermaid
flowchart TD
    A[Developer] --> B[Build Docker Image]
    B --> C[Docker Image]
    C --> D[Docker Login]
    D --> E[Docker Registry]
    E --> F[Docker Hub Repository]
    F --> G[Production Server]
    G --> H[Docker Pull]
    H --> I[Run Container]
```

## 3. Types of Docker Registry

| Registry                  | Description                                  |
| ------------------------- | -------------------------------------------- |
| Docker Hub                | Public and private image registry            |
| Private Registry          | Self-hosted registry for organizations       |
| Amazon ECR                | AWS managed container image registry         |
| Azure Container Registry  | Microsoft Azure image registry               |
| GitHub Container Registry | Stores container images using GitHub         |
| Google Artifact Registry  | Google Cloud artifact and container registry |

## 4. Docker Registry vs Repository vs Image

| Component  | Description                           |
| ---------- | ------------------------------------- |
| Registry   | Stores and distributes Docker images  |
| Repository | Collection of related images          |
| Image      | Blueprint used to create containers   |
| Tag        | Identifies a particular image version |

**Example:**

```text
docker.io/dakshata16/devops-backend:v1
```

- `docker.io` – Registry
- `dakshata16` – Docker Hub username / namespace
- `devops-backend` – Repository name
- `v1` – Image tag

## 5. Docker Hub

Docker Hub is the default cloud-based Docker Registry.

It allows developers to:

- Store Docker images.
- Share images publicly.
- Create private repositories.
- Manage image versions using tags.
- Pull images from anywhere.
- Integrate image publishing into CI/CD pipelines.

**Official Website:** https://hub.docker.com/

## 6. Docker Registry Workflow

```mermaid
flowchart TD
    A[Create Application] --> B[Write Dockerfile]
    B --> C[Build Image]
    C --> D[Login to Docker Hub]
    D --> E[Tag Image]
    E --> F[Push Image]
    F --> G[Image Stored in Registry]
    G --> H[Pull Image on Another Machine]
    H --> I[Run Container]
```

## 7. Docker Registry Commands

### Check Docker Version

```bash
docker --version
```

### List Local Docker Images

```bash
docker images
```

### Login to Docker Hub

```bash
docker login
```

### Logout from Docker Hub

```bash
docker logout
```

### Pull an Image

```bash
docker pull nginx
```

### Push an Image

```bash
docker push username/repository:tag
```

### Remove an Image

```bash
docker rmi image_name
```

## 8. Hands-on: Push Docker Image to Docker Hub

### Step 1: Create a Docker Hub Account

1. Visit https://hub.docker.com/
2. Create an account or sign in.
3. Navigate to Repositories.
4. Click Create Repository.
5. Enter the repository name: `devops-backend`.
6. Select Public or Private visibility.
7. Create the repository.

### Step 2: Create a Docker Image

```bash
docker build -t devops-backend .
```

### Step 3: Verify Docker Image

```bash
docker images
```

### Step 4: Login to Docker Hub

```bash
docker login
```

### Step 5: Tag the Docker Image

```bash
docker tag devops-backend:latest dakshata16/devops-backend:v1
```

### Step 6: Verify Tagged Image

```bash
docker images
```

### Step 7: Push Image to Docker Hub

```bash
docker push dakshata16/devops-backend:v1
```

### Step 8: Verify Image in Docker Hub

1. Open Docker Hub.
2. Navigate to My Repositories.
3. Open `devops-backend`.
4. Verify the uploaded `v1` image tag.

## 9. Hands-on: Pull Docker Image from Registry

You can download the published image on another machine.

### Step 1: Pull Image

```bash
docker pull dakshata16/devops-backend:v1
```

### Step 2: Verify Downloaded Image

```bash
docker images
```

### Step 3: Run Container

```bash
docker run -d -p 8080:80 --name backend-container dakshata16/devops-backend:v1
```

### Step 4: Verify Running Container

```bash
docker ps
```

### Step 5: Stop Container

```bash
docker stop backend-container
```

### Step 6: Remove Container

```bash
docker rm backend-container
```

## 10. Docker Image Tagging

Docker tags help identify different versions of an application.

**Example:**

```bash
docker tag devops-backend:latest dakshata16/devops-backend:v1

docker tag devops-backend:latest dakshata16/devops-backend:v2

docker tag devops-backend:latest dakshata16/devops-backend:production
```

Push individual versions:

```bash
docker push dakshata16/devops-backend:v1

docker push dakshata16/devops-backend:v2

docker push dakshata16/devops-backend:production
```

## 11. Private Docker Registry

A Private Docker Registry is used by organizations to store Docker images securely.

Only authorized users and systems can access private images.

**Common use cases:**

- Enterprise application deployment.
- Internal development environments.
- Secure CI/CD pipelines.
- Production image management.

### Login to Private Registry

```bash
docker login registry.example.com
```

### Tag an Image

```bash
docker tag devops-backend:latest registry.example.com/devops/devops-backend:v1
```

### Push an Image

```bash
docker push registry.example.com/devops/devops-backend:v1
```

### Pull an Image

```bash
docker pull registry.example.com/devops/devops-backend:v1
```

## 12. Run Your Own Docker Registry

Docker provides an official Registry image that can be used to create a self-hosted registry.

### Step 1: Create Registry Container

```bash
docker run -d -p 5000:5000 --restart=always --name local-registry registry:2
```

### Step 2: Verify Registry Container

```bash
docker ps
```

### Step 3: Tag Docker Image

```bash
docker tag devops-backend:latest localhost:5000/devops-backend:v1
```

### Step 4: Push Image to Local Registry

```bash
docker push localhost:5000/devops-backend:v1
```

### Step 5: Pull Image from Local Registry

```bash
docker pull localhost:5000/devops-backend:v1
```

### Step 6: Verify Images

```bash
docker images
```

**Note:** This local registry example is for learning. For production, configure TLS, authentication, access controls, and persistent storage.

## 13. Docker Registry vs Docker Hub

| Feature | Docker Registry                    | Docker Hub              |
| ------- | ---------------------------------- | ----------------------- |
| Meaning | Registry technology/service        | Hosted registry service |
| Hosting | Self-hosted or managed             | Docker-hosted service   |
| Control | Depends on deployment              | Docker-managed service  |
| Access  | Configurable                       | Public and private      |
| Usage   | Enterprise and custom environments | Developers and teams    |

## 14. Docker Registry Best Practices

- Use meaningful image tags instead of relying only on `latest`.
- Use private repositories for proprietary applications.
- Never store passwords or secrets inside Docker images.
- Enable TLS for registry communication.
- Use access tokens instead of account passwords in CI/CD.
- Scan images for security vulnerabilities.
- Remove unused images and outdated tags.
- Maintain image versioning.
- Configure persistent storage for self-hosted registries.
- Restrict access using authentication and permissions.
- Use image digests when an immutable image reference is required.

## 15. Common Docker Registry Troubleshooting

| Error                                              | Possible Solution                         |
| -------------------------------------------------- | ----------------------------------------- |
| denied: requested access to the resource is denied | Check login and repository permissions    |
| unauthorized: authentication required              | Run `docker login`                        |
| repository does not exist                          | Create the repository in Docker Hub       |
| tag does not exist                                 | Verify image name and tag                 |
| connection refused                                 | Check registry availability and port      |
| image push failed                                  | Verify registry credentials and network   |
| TLS certificate error                              | Verify registry certificate configuration |

## 16. Docker Registry Commands Cheat Sheet

| Command                          | Purpose                |
| -------------------------------- | ---------------------- |
| `docker login`                   | Login to registry      |
| `docker logout`                  | Logout from registry   |
| `docker pull nginx`              | Download image         |
| `docker push username/image:tag` | Upload image           |
| `docker tag image new-image`     | Tag an image           |
| `docker images`                  | List local images      |
| `docker rmi image`               | Remove image           |
| `docker image inspect image`     | Inspect image details  |
| `docker image ls`                | List images            |
| `docker manifest inspect image`  | Inspect image manifest |
| `docker search nginx`            | Search Docker Hub      |

## 17. Official Documentation

- [Docker Registry Documentation](https://docs.docker.com/registry/)
- [Docker Hub](https://hub.docker.com/)
- [Docker Image Push](https://docs.docker.com/reference/cli/docker/image/push/)
- [Docker Image Pull](https://docs.docker.com/reference/cli/docker/image/pull/)
- [Docker Login](https://docs.docker.com/reference/cli/docker/login/)
- [Docker Image Tag](https://docs.docker.com/reference/cli/docker/image/tag/)

---

<p align="center">
  <b>Happy Learning! 🐳</b><br/>
  <i>Learn Docker • Build Images • Push • Pull • Deploy</i>
</p>
