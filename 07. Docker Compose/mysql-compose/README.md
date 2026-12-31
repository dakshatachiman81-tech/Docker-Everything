# 6. Hands-on Project 2: MySQL with Docker Compose

### Objective

Create a MySQL database container with persistent storage using Docker Compose.

### Architecture

```mermaid
flowchart TB
    A[Docker Compose]
    A --> B[MySQL Service]
    B --> C[MySQL Container]
    C --> D[Docker Volume]
    D --> E[Persistent Database Data]
```

### Step 1: Create Project Directory

```bash
mkdir mysql-compose

cd mysql-compose
```

### Step 2: Create compose.yaml

```yaml
services:
  mysql:
    image: mysql:8.0
    container_name: mysql-db
    restart: unless-stopped

    environment:
      MYSQL_ROOT_PASSWORD: Root@123
      MYSQL_DATABASE: devopsdb

    ports:
      - "3307:3306"

    volumes:
      - mysql-data:/var/lib/mysql

volumes:
  mysql-data:
```

### Step 3: Start MySQL

```bash
docker compose up -d
```

### Step 4: Verify Container

```bash
docker compose ps
```

### Step 5: Connect to MySQL

```bash
docker exec -it mysql-db mysql -uroot -p
```

### Step 6: Verify Database

```sql
SHOW DATABASES;

USE devopsdb;

CREATE TABLE employees (
    id INT PRIMARY KEY,
    name VARCHAR(50)
);

INSERT INTO employees VALUES (1, 'Dakshata');

SELECT * FROM employees;
```

### Step 7: Stop and Remove Container

```bash
docker compose down
```

### Step 8: Recreate Container

```bash
docker compose up -d
```

### Step 9: Verify Data Persistence

```bash
docker exec -it mysql-db mysql -uroot -p
```

```sql
USE devopsdb;

SELECT * FROM employees;
```

**Expected Result:** Database records remain available because the MySQL data is stored in a named Docker Volume.
