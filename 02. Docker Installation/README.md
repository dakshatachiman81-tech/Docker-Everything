# 🐳 Docker Installation

![Docker](https://img.shields.io/badge/Docker-Installation-2496ED?logo=docker&logoColor=white)
![Platform](https://img.shields.io/badge/Platform-Windows%20%7C%20Linux%20%7C%20macOS-blue)

## 1. Docker Installation on Windows

Docker Desktop is used to install and manage Docker on Windows.

### Step 1: Download Docker Desktop

1. Visit the official Docker website.
2. Download Docker Desktop for Windows.
3. Run the downloaded installer.

[Download Docker Desktop](https://www.docker.com/products/docker-desktop/)

### Step 2: Install Docker Desktop

1. Run the Docker Desktop installer.
2. Select the WSL 2 backend option when prompted.
3. Complete the installation.
4. Restart your system if required.
5. Open Docker Desktop.

### Step 3: Start Docker Desktop

1. Open Docker Desktop.
2. Wait until Docker Engine starts.
3. Verify that Docker is running.

### Step 4: Verify Installation

Open PowerShell or Command Prompt and execute:

```bash
docker --version
docker version
docker info
```

## 2. Docker Installation on Linux (Ubuntu)

Docker Engine can be installed directly on Ubuntu.

### Step 1: Update Packages

```bash
sudo apt update
sudo apt upgrade -y
```

### Step 2: Install Required Packages

```bash
sudo apt install ca-certificates curl -y
```

### Step 3: Add Docker GPG Key

```bash
sudo install -m 0755 -d /etc/apt/keyrings

sudo curl -fsSL https://download.docker.com/linux/ubuntu/gpg \
-o /etc/apt/keyrings/docker.asc

sudo chmod a+r /etc/apt/keyrings/docker.asc
```

### Step 4: Add Docker Repository

```bash
echo \
"deb [arch=$(dpkg --print-architecture) signed-by=/etc/apt/keyrings/docker.asc] \
https://download.docker.com/linux/ubuntu \
$(. /etc/os-release && echo ${UBUNTU_CODENAME:-$VERSION_CODENAME}) stable" \
| sudo tee /etc/apt/sources.list.d/docker.list > /dev/null
```

### Step 5: Install Docker Engine

```bash
sudo apt update

sudo apt install docker-ce docker-ce-cli containerd.io \
docker-buildx-plugin docker-compose-plugin -y
```

### Step 6: Start Docker Service

```bash
sudo systemctl start docker
sudo systemctl enable docker
```

### Step 7: Verify Installation

```bash
sudo docker --version
sudo docker info
sudo docker run hello-world
```

### Step 8: Run Docker Without sudo (Optional)

```bash
sudo usermod -aG docker $USER
```

Log out and log back in for the group change to take effect.

**Note:** Membership in the Docker group grants root-level privileges. Only add trusted users.

## 3. Docker Installation on macOS

Docker Desktop is used to install Docker on macOS.

### Steps:

1. Visit the official Docker website.
2. Download Docker Desktop for Mac.
3. Select the correct version for Apple Silicon or Intel.
4. Open the downloaded installer.
5. Drag Docker into the Applications folder if prompted.
6. Start Docker Desktop.
7. Wait for Docker Engine to start.

Verify installation:

```bash
docker --version
docker info
docker run hello-world
```

## 4. Verify Docker Installation

After installation, execute the following commands:

| Command                  | Description                         |
| ------------------------ | ----------------------------------- |
| `docker --version`       | Displays Docker version             |
| `docker version`         | Displays client and server versions |
| `docker info`            | Displays Docker system information  |
| `docker images`          | Lists available images              |
| `docker ps`              | Lists running containers            |
| `docker run hello-world` | Tests Docker installation           |

## 5. Common Installation Issues

| Issue                           | Solution                           |
| ------------------------------- | ---------------------------------- |
| Docker Engine not starting      | Start or restart Docker Desktop    |
| WSL 2 error on Windows          | Update or enable WSL 2             |
| Permission denied on Linux      | Check Docker group permissions     |
| Docker command not found        | Check Docker installation and PATH |
| Cannot connect to Docker Daemon | Ensure Docker service is running   |

## 6. Official Documentation

- [Docker Desktop for Windows](https://docs.docker.com/desktop/setup/install/windows-install/)
- [Docker Engine on Ubuntu](https://docs.docker.com/engine/install/ubuntu/)
- [Docker Desktop for macOS](https://docs.docker.com/desktop/setup/install/mac-install/)
- [Docker Post-installation Steps](https://docs.docker.com/engine/install/linux-postinstall/)

---

<p align="center">
  <b>🐳 Install Docker | Verify Docker | Start Containerization</b>
</p>
