# EgoHR Backend

The backend REST API for EgoHR, a modular human resources management platform built with FastAPI.

## Technology Stack

- Python 3.12
- FastAPI
- uv
- Pydantic Settings
- Pytest
- Ruff

## Getting Started

Install dependencies:

```bash
uv sync
```

Configure environment variables:

```bash
cp .env.example .env
```

Start the development server:

```bash
uv run fastapi dev app/main.py
```

## API Endpoints

| Endpoint | Description |
|---|---|
| `/` | Application information |
| `/api/v1/health` | Application health check |
| `/docs` | Swagger documentation |
| `/redoc` | ReDoc documentation |

## Testing

```bash
uv run pytest
```

## Test Coverage

```bash
uv run pytest --cov=app --cov-report=term-missing
```

## Code Quality

```bash
uv run ruff check .
uv run ruff format .
```

## Architecture

EgoHR follows a modular monolith architecture with separate layers for API routing, business logic, data access, validation and application configuration.