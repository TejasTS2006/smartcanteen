
from app import create_app


def test_app_creation():
    app = create_app("testing")
    assert app is not None


def test_health_route():
    app = create_app("testing")
    client = app.test_client()

    response = client.get("/health")

    assert response.status_code == 200
