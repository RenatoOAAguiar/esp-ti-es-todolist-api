"""Testes dos controladores (endpoints) de tarefas."""

from fastapi.testclient import TestClient


def test_documentation_route(client: TestClient) -> None:
    """Deve expor os links de documentação da API."""

    response = client.get("/api/documentation")

    assert response.status_code == 200
    assert response.json()["swagger"] == "/api/docs"
    assert response.json()["openapi"] == "/api/openapi.json"


def test_create_and_get_task(client: TestClient) -> None:
    """Deve criar tarefa e recuperá-la por id."""

    payload = {"title": "Estudar", "description": "SQLAlchemy"}
    created = client.post("/api/v1/tasks", json=payload)

    assert created.status_code == 201
    task_id = created.json()["id"]

    fetched = client.get(f"/api/v1/tasks/{task_id}")
    assert fetched.status_code == 200
    assert fetched.json()["title"] == payload["title"]


def test_complete_task_endpoint(client: TestClient) -> None:
    """Deve marcar tarefa como concluída."""

    created = client.post("/api/v1/tasks", json={"title": "Finalizar", "description": None})
    task_id = created.json()["id"]

    completed = client.patch(f"/api/v1/tasks/{task_id}/complete")

    assert completed.status_code == 200
    assert completed.json()["is_completed"] is True


def test_list_tasks_by_status(client: TestClient) -> None:
    """Deve filtrar tarefas via query string de status."""

    pending = client.post("/api/v1/tasks", json={"title": "Pendente", "description": None})
    done = client.post("/api/v1/tasks", json={"title": "Concluida", "description": None})
    client.patch(f"/api/v1/tasks/{done.json()['id']}/complete")

    response = client.get("/api/v1/tasks", params={"status": "completed"})

    assert response.status_code == 200
    assert len(response.json()) == 1
    assert response.json()[0]["id"] == done.json()["id"]
    assert response.json()[0]["is_completed"] is True
    assert response.json()[0]["id"] != pending.json()["id"]


def test_delete_task(client: TestClient) -> None:
    """Deve excluir tarefa e retornar 404 ao buscar novamente."""

    created = client.post("/api/v1/tasks", json={"title": "Remover", "description": None})
    task_id = created.json()["id"]

    deleted = client.delete(f"/api/v1/tasks/{task_id}")
    assert deleted.status_code == 204

    missing = client.get(f"/api/v1/tasks/{task_id}")
    assert missing.status_code == 404
