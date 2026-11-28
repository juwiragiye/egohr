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
## Database Infrastructure

EgoHR uses PostgreSQL with asynchronous SQLAlchemy and asyncpg for database operations. Alembic manages database schema migrations.

### Start the database services

From the project root:

```bash
docker compose up -d
```

### Development services

| Service | Address |
|---|---|
| FastAPI | http://localhost:8000 |
| Swagger UI | http://localhost:8000/docs |
| pgAdmin | http://localhost:5050 |
| PostgreSQL | localhost:5432 |

### Database migrations

From the backend directory:

```bash
uv run alembic current
uv run alembic upgrade head
```

Generate a migration after modifying database models:

```bash
uv run alembic revision --autogenerate -m "description"
```

Review generated migrations before applying them.

### Database health

```bash
curl http://localhost:8000/api/v1/health/db
```

### Integration testing

```bash
uv run pytest -m integration
```

### Unit testing

```bash
uv run pytest -m "not integration"
```

Database credentials must be configured in `.env`. Never commit sensitive credentials to version control.