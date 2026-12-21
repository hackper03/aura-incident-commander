
# AURA Incident Commander

AI-powered DevOps and SRE incident investigation platform.

AURA helps engineering teams investigate production incidents by combining AI-powered reasoning, retrieval-augmented generation (RAG), observability data, and incident management workflows.

## Current Features

- FastAPI backend
- Health check endpoint
- Interactive Swagger API documentation

## Technology Stack

- Python 3.12
- FastAPI
- Uvicorn
- Pydantic Settings
- uv

## Local Development

### Prerequisites

- Python 3.12 (managed using uv)
- uv

### Setup

Clone the repository and enter the project directory:

```bash
cd aura-incident-commander
```

Create and activate the virtual environment:

```bash
uv venv --python 3.12
source .venv/bin/activate
```

Install dependencies:

```bash
uv sync
```

Start the backend:

```bash
uv run uvicorn backend.app.main:app --reload
```

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/` | Application information |
| GET | `/health` | Health check |

Interactive API documentation: `http://127.0.0.1:8000/docs`

## Project Status

Currently building the foundational backend. See [docs/progress.md](docs/progress.md) for development progress.
