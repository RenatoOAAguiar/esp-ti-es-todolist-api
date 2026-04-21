"""Testes unitários da camada de serviço de tarefas."""

import pytest
from fastapi import HTTPException
from sqlalchemy.orm import Session

from app.schemas.task import TaskCreate, TaskStatus, TaskUpdate
from app.services.task_service import TaskService


def test_create_task(session: Session) -> None:
    """Deve criar tarefa com status pendente por padrão."""

    service = TaskService(session)
    task = service.create(TaskCreate(title="Nova tarefa", description="Descrição"))

    assert task.id is not None
    assert task.is_completed is False


def test_list_tasks_with_status_filter(session: Session) -> None:
    """Deve filtrar tarefas por status corretamente."""

    service = TaskService(session)
    pending = service.create(TaskCreate(title="Pendente", description=None))
    completed = service.create(TaskCreate(title="Concluída", description=None))
    service.mark_completed(completed.id)

    pending_items = service.list_tasks(TaskStatus.pending, skip=0, limit=10)
    completed_items = service.list_tasks(TaskStatus.completed, skip=0, limit=10)

    assert [task.id for task in pending_items] == [pending.id]
    assert [task.id for task in completed_items] == [completed.id]


def test_update_task(session: Session) -> None:
    """Deve atualizar campos da tarefa."""

    service = TaskService(session)
    task = service.create(TaskCreate(title="Inicial", description="abc"))

    updated = service.update(task.id, TaskUpdate(title="Atualizada", is_completed=True))

    assert updated.title == "Atualizada"
    assert updated.is_completed is True


def test_delete_task(session: Session) -> None:
    """Deve remover tarefa existente."""

    service = TaskService(session)
    task = service.create(TaskCreate(title="Excluir", description=None))

    service.delete(task.id)

    with pytest.raises(HTTPException) as exc:
        service.get_by_id(task.id)
    assert exc.value.status_code == 404
