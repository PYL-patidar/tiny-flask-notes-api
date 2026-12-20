# Tiny Flask Notes API

A simple Python Flask application with three API endpoints. The application is containerized using Docker.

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
- Network access using local IP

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
docker build -t tiny-flask-notes .
```

### 2. Run Docker Container

```bash
docker run -d -p 8000:8000 --name notes-app tiny-flask-notes
```

### 3. Verify Running Container

```bash
docker ps
docker logs notes-app
```

### 4. Test API Endpoints

Open these URLs in your browser:

- http://localhost:8000/
- http://localhost:8000/notes
- http://localhost:8000/health

### 5. Access Using Local Network IP

The application can also be accessed using your system's local IPv4 address.

Find your IP address using PowerShell:

```powershell
ipconfig
```

Find the IPv4 address under your active Wi-Fi adapter.

Example:

```text
IPv4 Address: 192.168.1.5
```

Access the endpoints:

- `http://192.168.1.5:8000/`
- `http://192.168.1.5:8000/notes`
- `http://192.168.1.5:8000/health`

**Note:** Network access depends on firewall settings and network configuration. Use your actual local IP instead of the example address.

### 6. Stop and Remove Container

Stop the container:

```bash
docker stop notes-app
```

Remove the container:

```bash
docker rm notes-app
```

## Docker Configuration

- Image Name: `tiny-flask-notes`
- Container Name: `notes-app`
- Application Port: `8000`
- Host Binding: `0.0.0.0`
