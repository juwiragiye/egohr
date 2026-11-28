from unittest.mock import AsyncMock

import pytest
from sqlalchemy.exc import SQLAlchemyError

from app.db.session import get_db
from app.main import app


@pytest.fixture
def mock_db():
    session = AsyncMock()

    async def override_get_db():
        yield session

    app.dependency_overrides[get_db] = override_get_db

    yield session

    app.dependency_overrides.pop(get_db, None)


def test_database_health_success(client, mock_db):
    response = client.get("/api/v1/health/db")

    assert response.status_code == 200
    assert response.json() == {
        "status": "healthy",
        "database": "connected",
    }

    mock_db.execute.assert_awaited_once()


def test_database_health_failure(client, mock_db):
    mock_db.execute.side_effect = SQLAlchemyError("Database unavailable")

    response = client.get("/api/v1/health/db")

    assert response.status_code == 503
    assert response.json() == {"detail": "Database unavailable"}
