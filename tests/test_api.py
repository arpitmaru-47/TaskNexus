import pytest
from app import create_app
from app.database import tasks_collection


@pytest.fixture
def client():
    app = create_app()
    app.config["TESTING"] = True

    with app.test_client() as client:
        yield client


def test_home(client):
    response = client.get("/")

    assert response.status_code == 200
    assert response.json["application"] == "TaskNexus"


def test_health(client):
    response = client.get("/health")

    assert response.status_code == 200
    assert response.json["status"] == "healthy"


def test_task_crud(client):
    task_id = None

    try:
        # CREATE
        response = client.post(
            "/tasks",
            json={
                "title": "Learn Kubernetes",
                "description": "Practice deployments"
            }
        )

        assert response.status_code == 201
        task_id = response.json["task_id"]

        # READ
        response = client.get(f"/tasks/{task_id}")

        assert response.status_code == 200
        assert response.json["title"] == "Learn Kubernetes"

        # UPDATE
        response = client.put(
            f"/tasks/{task_id}",
            json={"completed": True}
        )

        assert response.status_code == 200

        response = client.get(f"/tasks/{task_id}")
        assert response.json["completed"] is True

        # DELETE
        response = client.delete(f"/tasks/{task_id}")

        assert response.status_code == 200

        response = client.get(f"/tasks/{task_id}")
        assert response.status_code == 404

    finally:
        if task_id:
            from bson import ObjectId
            tasks_collection.delete_one({"_id": ObjectId(task_id)})
            