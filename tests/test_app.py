import pytest
from app import app, todos


@pytest.fixture
def client():
    app.config["TESTING"] = True

    with app.test_client() as client:
        yield client


def setup_function():
    todos.clear()


def test_home_page(client):
    response = client.get("/")

    assert response.status_code == 200


def test_health(client):
    response = client.get("/health")

    assert response.status_code == 200
    assert response.json["status"] == "healthy"


def test_add_todo(client):
    response = client.post(
        "/add",
        data={"todo": "Learn Docker"},
        follow_redirects=True
    )

    assert response.status_code == 200
    assert "Learn Docker" in response.data.decode()


def test_delete_todo(client):
    todos.append("Learn Kubernetes")

    response = client.get("/delete/0")

    assert response.status_code == 302
    assert len(todos) == 0
