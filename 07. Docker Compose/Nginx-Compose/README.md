## Hands-on Project 1: NGINX Using Docker Compose

### Objective

Deploy an NGINX web server using Docker Compose.

### Step 1: Create Project Directory

```bash
mkdir docker-compose-nginx

cd docker-compose-nginx
```

### Step 2: Create compose.yaml

```yaml
services:
  nginx:
    image: nginx:latest
    container_name: nginx-server
    ports:
      - "8080:80"
    restart: unless-stopped
```

### Step 3: Start the Container

```bash
docker compose up -d
```

### Step 4: Verify Container

```bash
docker compose ps
```

### Step 5: Access NGINX

Open your browser:

```text
http://localhost:8080
```

### Step 6: View Logs

```bash
docker compose logs -f nginx
```

### Step 7: Stop Application

```bash
docker compose down
```

### Expected Output

The NGINX welcome page should appear in your browser.

---
