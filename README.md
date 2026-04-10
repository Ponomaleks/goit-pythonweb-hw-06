# GoIT Python Web HW-06
# University Database Management System (SQLAlchemy & Docker)

This project implements a university database management system using **SQLAlchemy ORM**. The environment is fully containerized with **Docker**, handles database migrations automatically via **Alembic**, seeds the database with realistic test data (**Faker**), and provides a set of analytical SQL queries.

## 🛠 Tech Stack
* **Python 3.14** (SQLAlchemy ORM)
* **PostgreSQL 15** (Relational Database)
* **Alembic** (Database Migrations)
* **Docker & Docker Compose** (Containerization)
* **Faker** (Data Generation)
* **pgAdmin 4** (Web-based GUI for Database Management)

---

## Quick Start

From the project root, run:

```bash
docker-compose up -d --build
```

That command will build images (if needed) and start all services in the background.

## View Logs (Analytical Reports)

To follow application logs in real time (it demonstrates analytics), run:

```bash
docker logs -f python_app
```

## Useful Commands

### Container Management

Stop the system:

```bash
docker-compose down
```

View analytical reports (logs):

```bash
docker logs -f python_app
```
Note: Use Ctrl + C to exit log view without stopping the container.

Restart the application (to re-run reports):

```bash
docker-compose restart app
```

### Database Migrations (Alembic)

Create a new migration:

```bash
docker-compose exec app alembic revision --autogenerate -m "migration description"
```

Update database to the latest version:

```bash
docker-compose exec app alembic upgrade head
```

## Connection Settings

### pgAdmin 4

- URL: http://localhost:5050
- Email: admin@admin.com
- Password: admin

### Database Connection (inside pgAdmin)

Use these settings when registering the PostgreSQL server in pgAdmin:

- Host name: host.docker.internal
- Port: 5432
- Database name: university_db
- Username: postgres
- Password: mysecretpassword
