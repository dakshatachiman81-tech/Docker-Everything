## Hands-on Project 3: Multi-Container Application

### Objective

Deploy a web application and MySQL database together using Docker Compose.

### Architecture Diagram

```mermaid
flowchart TB
    A[User Browser]
    A --> B[Web Application]

    B --> C[Application Container]
    C --> D[Docker Network]

    D --> E[MySQL Container]
    E --> F[MySQL Volume]

    F --> G[Persistent Database Storage]
```

### Project Structure

```text
docker-compose-project/
│
├── compose.yaml
├── Dockerfile
│
└── app/
    ├── app.py
    └── requirements.txt
```

### Step 1: Create app.py

```python
from flask import Flask
import mysql.connector

app = Flask(__name__)

@app.route("/")
def home():
    return "Docker Compose Multi-Container Application"

@app.route("/health")
def health():
    return {"status": "Healthy"}

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
```

### Step 2: Create requirements.txt

```text
flask
mysql-connector-python
```

### Step 3: Create Dockerfile

```dockerfile
FROM python:3.12-slim

WORKDIR /app

COPY app/requirements.txt .

RUN pip install --no-cache-dir -r requirements.txt

COPY app/ .

EXPOSE 5000

CMD ["python", "app.py"]
```

### Step 4: Create compose.yaml

```yaml
services:
  web:
    build: .
    container_name: flask-app
    ports:
      - "5000:5000"
    depends_on:
      mysql:
        condition: service_healthy
    restart: unless-stopped

  mysql:
    image: mysql:8.0
    container_name: mysql-db

    environment:
      MYSQL_ROOT_PASSWORD: Root@123
      MYSQL_DATABASE: devopsdb

    volumes:
      - mysql-data:/var/lib/mysql

    healthcheck:
      test:
        ["CMD", "mysqladmin", "ping", "-h", "localhost", "-uroot", "-pRoot@123"]
      interval: 10s
      timeout: 5s
      retries: 5

    restart: unless-stopped

volumes:
  mysql-data:
```

### Step 5: Build and Start Application

```bash
docker compose up -d --build
```

### Step 6: Verify Services

```bash
docker compose ps
```

### Step 7: Access Application

Open:

```text
http://localhost:5000
```

Health endpoint:

```text
http://localhost:5000/health
```

### Step 8: View Logs

```bash
docker compose logs -f
```

### Step 9: Stop Application

```bash
docker compose down
```

**Note:** This example demonstrates service orchestration and connectivity. The Flask application does not yet execute database queries; add a database connection and query logic to implement full database integration.

---
