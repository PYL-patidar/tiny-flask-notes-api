# Tiny Flask Notes API

A REST API built using Python and Flask, containerized with Docker and integrated with PostgreSQL for persistent data storage. Docker Compose is used to manage the application and database services.

## Tech Stack

- Python 3.12
- Flask
- PostgreSQL
- Docker & Docker Compose
- Git & GitHub

## Features

- Flask application with welcome and health check endpoints.
- Create and retrieve notes using API endpoints.
- Store notes in a PostgreSQL database.
- Configure database credentials using environment variables.
- Automatic database table creation.
- Database connection retry mechanism.
- Docker-based application containerization.
- Manage Flask and PostgreSQL services using Docker Compose.
- Persistent database storage using Docker volumes.

## Project Structure

```text
tiny-flask-notes-api/
│
├── app/
│   └── ...
├── Dockerfile
├── docker-compose.yml
├── requirements.txt
├── .dockerignore
├── .gitignore
├── .env
└── README.md
```

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/` | Returns a welcome message |
| POST | `/notes` | Adds a new note |
| GET | `/notes` | Displays saved notes |
| GET | `/health` | Checks application status |

## Docker Setup

### Build Docker Image

```bash
docker build -t tiny-flask-notes .
```

### Run Docker Container

```bash
docker run -d -p 8000:8000 --name notes-app tiny-flask-notes
```

### Check Running Container

```bash
docker ps
docker logs notes-app
```

## Docker Compose Setup

The application uses two services:

| Service | Description |
|---|---|
| app | Runs the Flask application |
| db | Runs the PostgreSQL database |

### 1. Configure Environment Variables

Create a `.env` file and add your database credentials.

The `.env` file is excluded from Git using `.gitignore`.

### 2. Build and Start Services

```bash
docker compose up --build
```

### 3. Verify Data Persistence

Stop the services:

```bash
docker compose down
```

Start them again:

```bash
docker compose up -d
```

Previously saved notes remain available because PostgreSQL data is stored in a named Docker volume.

## Local Network Access

Find your local IPv4 address using PowerShell:

```powershell
ipconfig
```

Access the application using:

```text
http://<your-local-ip>:8000
```

Network access depends on firewall and network configuration.

## Stop and Remove Containers

```bash
docker compose down
```

**Note:** Avoid using `docker compose down -v` when you want to preserve database data.
