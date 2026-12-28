# Tiny Flask Notes API

A containerized REST API built with Python, Flask, and PostgreSQL. This project demonstrates backend development and practical DevOps practices, including Docker, multi-stage builds, automated testing, code quality checks, and CI automation using GitHub Actions.

## Features

- **RESTful API:** Create, read, update, and delete notes.
- **PostgreSQL Integration:** Store and manage notes using a relational database.
- **Input Validation:** Handle invalid requests with appropriate HTTP error responses.
- **Modular Architecture:** Separate application logic into Routes, Services, and Models.
- **Docker & Docker Compose:** Containerize the application and manage multiple services.
- **Multi-Stage Build:** Optimize the final Docker image by separating build and runtime stages.
- **CI Automation:** Automate testing, linting, and Docker builds using GitHub Actions.

## Tech Stack

| Technology | Purpose |
|---|---|
| Python | Programming language |
| Flask | REST API framework |
| PostgreSQL | Relational database |
| Psycopg | PostgreSQL database adapter |
| Docker | Application containerization |
| Docker Compose | Multi-container management |
| Pytest | Automated testing |
| Ruff | Code linting |
| GitHub Actions | CI automation |

## Project Structure

```text
tiny-flask-notes-api/
│
├── app/
│   ├── __init__.py
│   ├── app.py
│   ├── models/
│   │   └── notes.py
│   ├── routers/
│   │   ├── main.py
│   │   └── notes.py
│   └── services/
│       └── notes_service.py
│
├── tests/
│   └── test_app.py
│
├── .github/
│   └── workflows/
│       └── ci.yml
│
├── .dockerignore
├── .gitignore
├── Dockerfile
├── docker-compose.yml
├── requirements.txt
└── README.md
```

## API Endpoints

The API provides the following endpoints for managing notes.

| Method | Endpoint | Description |
|---|---|---|
| GET | `/` | Application welcome endpoint |
| GET | `/health` | Health check |
| GET | `/notes` | Retrieve all notes |
| GET | `/notes/<id>` | Retrieve a specific note |
| POST | `/notes` | Create a new note |
| PUT | `/notes/<id>` | Update an existing note |
| DELETE | `/notes/<id>` | Delete a note |

### Example: Create a Note

**Request:**

```http
POST /notes
Content-Type: application/json
```

```json
{
  "content": "Learning Docker and CI/CD"
}
```

**Response:**

```json
{
  "id": 1,
  "content": "Learning Docker and CI/CD"
}
```

**Status:** `201 Created`

### Input Validation

The API validates incoming requests and handles invalid data, including:

- Missing content.
- Empty or whitespace-only content.
- Invalid JSON.
- Non-string content.

Invalid requests return an appropriate `400 Bad Request` response.

Example:

```json
{
  "error": "Content is required."
}
```

## Local Development Setup

### 1. Clone the Repository

```bash
git clone https://github.com/PYL-patidar/tiny-flask-notes-api.git

cd tiny-flask-notes-api
```

### 2. Create a Virtual Environment

```bash
python -m venv .venv
```

Activate it on Windows PowerShell:

```powershell
.venv\Scripts\Activate.ps1
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure Environment Variables

Configure the PostgreSQL connection string using the `DATABASE_URL` environment variable.

Example for Windows PowerShell:

```powershell
$env:DATABASE_URL = "postgresql://postgres:password@localhost:5432/notesdb"
```

Replace the example credentials and database name with your actual PostgreSQL configuration.

Ensure PostgreSQL is running and accessible before starting the application.

### 5. Run the Application

```bash
python -m app.app
```

The application will be available at:

```text
http://localhost:8000
```

## Docker Setup

### Build the Docker Image

```bash
docker build -t devdeploy .
```

### Run the Container

```bash
docker run -d -p 8000:8000 --name notes-api devdeploy:latest
```

The application container requires access to a running PostgreSQL database and the correct `DATABASE_URL` configuration.

### Docker Compose

Docker Compose runs the Flask application and PostgreSQL database together.

Start the services:

```bash
docker compose up -d --build
```

Check running containers:

```bash
docker compose ps
```

View logs:

```bash
docker compose logs -f
```

Stop the services:

```bash
docker compose down
```

## Multi-Stage Docker Build

The project uses a multi-stage Dockerfile to separate dependency installation from the final runtime image.

**Builder Stage**
- Installs application dependencies.
- Prepares the required runtime packages.

**Runtime Stage**
- Uses a minimal runtime image.
- Copies only the required application files and dependencies.
- Avoids carrying unnecessary build files into the final image.

Build the optimized image:

```bash
docker build -t devdeploy:optimized .
```

Compare image sizes:

```bash
docker images
```

## Testing

Automated tests are implemented using Pytest.

Run the test suite:

```bash
python -m pytest -v
```

Current tests cover:

- Health endpoint.
- Successful note creation.
- Empty note validation.
- Missing content validation.
- Invalid JSON handling.
- Invalid content data.

## Code Quality

Ruff is used to check Python code quality and import formatting.

Run lint checks:

```bash
ruff check .
```

Automatically fix supported linting issues:

```bash
ruff check . --fix
```

## Continuous Integration

GitHub Actions automates code quality checks and Docker image verification.

Workflow configuration:

```text
.github/workflows/ci.yml
```

The workflow contains three jobs:

| Job | Responsibility |
|---|---|
| Lint | Checks Python code using Ruff |
| Test | Runs automated tests using Pytest |
| Docker Build | Verifies that the Docker image builds successfully |

The Docker Build job runs only after the Lint and Test jobs succeed.

The workflow is triggered automatically on repository pushes and pull requests.

This helps identify code quality issues, test failures, and Docker build problems before changes are merged.

## DevOps Concepts Practiced

Through this project, I gained practical experience with:

- Application containerization.
- Multi-container management.
- Multi-stage Docker builds.
- Environment-based configuration.
- Automated testing and linting.
- CI workflow automation.
- Git version control and pull request workflows.
- Docker image optimization.
