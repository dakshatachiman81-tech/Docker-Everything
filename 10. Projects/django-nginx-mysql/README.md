# 🐍 Django + Nginx + MySQL | Docker Compose

A simple containerized Task Manager application built using Django, Nginx, and MySQL. The project demonstrates multi-container application deployment, reverse proxy configuration, Docker networking, and persistent database storage using Docker Compose.

## 🏗️ Architecture

```text
          User Browser
               |
               v
        Nginx Container
          Port 8080
               |
               v
        Django Container
         Gunicorn :8000
               |
               v
        MySQL Container
          Port 3306
               |
               v
        Persistent Volume
```

## 🛠️ Technologies Used

- **Django** – Python web framework
- **Nginx** – Reverse proxy and web server
- **Gunicorn** – Django application server
- **MySQL 8.0** – Relational database
- **Docker** – Application containerization
- **Docker Compose** – Multi-container orchestration

## 📁 Project Structure

```text
django-nginx-mysql/
│
├── app/
│   ├── config/
│   ├── core/
│   └── manage.py
│
├── nginx/
│   └── default.conf
│
├── Dockerfile
├── docker-compose.yml
├── requirements.txt
└── .dockerignore
```

## ⚙️ Application Features

- Add, view, complete, and delete tasks.
- Django backend with Gunicorn.
- Nginx reverse proxy configuration.
- MySQL database integration.
- Docker Compose service orchestration.
- Persistent MySQL storage using Docker volumes.
- Container-to-container communication through a bridge network.

## 🚀 Deployment

**1. Clone the repository**

```bash
git clone <your-repository-url>
cd django-nginx-mysql
```

**2. Build Docker images**

```bash
docker compose build
```

**3. Start containers**

```bash
docker compose up -d
```

**4. Create database migrations**

```bash
docker compose exec web python manage.py makemigrations core
```

**5. Apply migrations**

```bash
docker compose exec web python manage.py migrate
```

**6. Verify containers**

```bash
docker compose ps
```

## 🌐 Access Application

```text
http://localhost:8080
```

## 🐳 Useful Docker Commands

| Command                        | Description                |
| ------------------------------ | -------------------------- |
| `docker compose ps`            | List containers            |
| `docker compose logs -f`       | View live logs             |
| `docker compose logs nginx`    | View Nginx logs            |
| `docker compose restart`       | Restart services           |
| `docker compose down`          | Stop and remove containers |
| `docker compose up -d --build` | Rebuild and start services |

## 🎯 Key Learning Outcomes

- Dockerfile creation and image building.
- Multi-container application deployment.
- Docker Compose networking.
- Nginx reverse proxy configuration.
- Django and MySQL integration.
- Persistent database storage using Docker volumes.

---

\<p align="center">
&#x20; \<b>Built to practice Docker, Django, Nginx and MySQL.\</b>
\</p>
