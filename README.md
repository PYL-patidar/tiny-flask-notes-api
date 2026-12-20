# Tiny Flask Notes API

## Project Overview

A simple Python Flask web application with three API endpoints. The application is containerized using Docker.

## Technologies Used

- Python 3.12
- Flask
- Docker
- Git & GitHub

## Features

- Welcome message endpoint
- Notes API (in-memory storage)
- Health check endpoint
- Docker containerization

## Project Structure

```text
tiny-flask-notes-api/
│
├── app.py
├── requirements.txt
├── Dockerfile
├── .dockerignore
├── .gitignore
└── README.md
```

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/` | Returns a welcome message |
| GET | `/notes` | Returns a list of notes |
| GET | `/health` | Returns application health status |

## Run Locally

Install dependencies:

```bash
pip install -r requirements.txt
```

Start the application:

```bash
python app.py
```

Application URL:

`http://localhost:8000`

## Docker Setup

### 1. Build Docker Image

```bash
docker build -t devdeploy .
```

### 2. Run Docker Container

```bash
docker run -d -p 8000:8000 --name notes-app devdeploy:latest
```

### 3. Verify Running Container

```bash
docker ps
docker logs notes-app
```

### 4. Test API Endpoints

Open the following URLs in your browser:

- http://localhost:8000/
- http://localhost:8000/notes
- http://localhost:8000/health

### 5. Stop and Remove Container

```bash
docker stop notes-app
docker rm notes-app
```

## Docker Image and Container

- Image Name: `devdeploy`
- Container Name: `notes-app`
- Application Port: `8000`
