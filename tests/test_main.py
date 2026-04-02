import json
from app.main import create_app

app = create_app()


def test_home():
    client = app.test_client()
    response = client.get("/")
    assert response.status_code == 200
    assert response.get_json()["message"] == "API is running successfully"


def test_get_tasks():
    client = app.test_client()
    response = client.get("/tasks")
    assert response.status_code == 200
    assert isinstance(response.get_json(), list)


def test_get_single_task():
    client = app.test_client()
    response = client.get("/tasks/1")
    assert response.status_code == 200
    assert response.get_json()["id"] == 1


def test_get_single_task_not_found():
    client = app.test_client()
    response = client.get("/tasks/999")
    assert response.status_code == 404
    assert response.get_json()["error"] == "Task not found"


def test_add_task():
    client = app.test_client()
    payload = {"title": "Write GitHub Actions workflow"}
    response = client.post(
        "/tasks",
        data=json.dumps(payload),
        content_type="application/json",
    )
    assert response.status_code == 201
    assert response.get_json()["title"] == "Write GitHub Actions workflow"
    assert response.get_json()["done"] is False


def test_add_task_without_title():
    client = app.test_client()
    response = client.post(
        "/tasks",
        data=json.dumps({}),
        content_type="application/json",
    )
    assert response.status_code == 400
    assert response.get_json()["error"] == "Title is required"


def test_add_task_with_empty_title():
    client = app.test_client()
    response = client.post(
        "/tasks",
        data=json.dumps({"title": "   "}),
        content_type="application/json",
    )
    assert response.status_code == 400
    assert response.get_json()["error"] == "Title is required"


def test_update_task_title():
    client = app.test_client()
    payload = {"title": "Updated Task Title"}
    response = client.put(
        "/tasks/1",
        data=json.dumps(payload),
        content_type="application/json",
    )
    assert response.status_code == 200
    assert response.get_json()["title"] == "Updated Task Title"


def test_update_task_done_status():
    client = app.test_client()
    payload = {"done": True}
    response = client.put(
        "/tasks/1",
        data=json.dumps(payload),
        content_type="application/json",
    )
    assert response.status_code == 200
    assert response.get_json()["done"] is True


def test_update_task_not_found():
    client = app.test_client()
    payload = {"title": "New Title"}
    response = client.put(
        "/tasks/999",
        data=json.dumps(payload),
        content_type="application/json",
    )
    assert response.status_code == 404
    assert response.get_json()["error"] == "Task not found"


def test_delete_task():
    client = app.test_client()
    response = client.delete("/tasks/2")
    assert response.status_code == 200
    assert response.get_json()["message"] == "Task deleted successfully"


def test_delete_task_not_found():
    client = app.test_client()
    response = client.delete("/tasks/999")
    assert response.status_code == 404
    assert response.get_json()["error"] == "Task not found"