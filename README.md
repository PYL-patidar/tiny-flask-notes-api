# Tiny Flask Notes API

A small Python Flask web app with three GET routes.

## Requirements

- Python 3.9+
- pip

## Setup

```bash
# Create and activate a virtual environment
python -m venv .venv

# Windows PowerShell
.venv\\Scripts\\Activate.ps1

# macOS / Linux
source .venv/bin/activate

# Install dependencies
pip install -r requirements.txt
```

## Run the application

```bash
python app.py
```

The app runs at `http://127.0.0.1:5000`.

## API routes

| Method | Route | Response |
|---|---|---|
| GET | `/` | Welcome message |
| GET | `/notes` | List of notes stored in memory |
| GET | `/health` | `{"status": "ok"}` |

## Test the routes

Open these addresses in your browser, or use curl:

```bash
curl http://127.0.0.1:5000/
curl http://127.0.0.1:5000/notes
curl http://127.0.0.1:5000/health
```

## Note about storage

Notes are stored in a Python list in application memory. They are not saved to a database or file, so they reset when the application restarts.

## Project structure

```text
tiny-flask-notes-api/
├── app.py
├── requirements.txt
├── .gitignore
└── README.md
```
