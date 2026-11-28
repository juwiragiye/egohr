from app.core.config import settings


def test_root_status_code(client):
    response = client.get("/")

    assert response.status_code == 200


def test_root_response(client):
    response = client.get("/")

    assert response.json() == {
        "message": f"Welcome to {settings.APP_NAME}",
        "version": settings.APP_VERSION,
    }
