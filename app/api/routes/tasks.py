"""Rotas RESTful de tarefas."""

from typing import Annotated

from fastapi import APIRouter, Depends, Query, Response, status
from sqlalchemy.orm import Session

from app.db.session import get_session
from app.schemas.task import TaskCreate, TaskResponse, TaskStatus, TaskUpdate
from app.services.task_service import TaskService

router = APIRouter(prefix="/tasks", tags=["tasks"])
SessionDep = Annotated[Session, Depends(get_session)]


@router.post("", response_model=TaskResponse, status_code=status.HTTP_201_CREATED)
def create_task(payload: TaskCreate, session: SessionDep) -> TaskResponse:
    """Cria uma nova tarefa."""

    task = TaskService(session).create(payload)
    return TaskResponse.model_validate(task)


@router.get("", response_model=list[TaskResponse])
def list_tasks(
    session: SessionDep,
    status_filter: Annotated[TaskStatus | None, Query(alias="status")] = None,
    skip: Annotated[int, Query(ge=0)] = 0,
    limit: Annotated[int, Query(ge=1, le=100)] = 20,
) -> list[TaskResponse]:
    """Lista tarefas com filtro opcional por status."""

    tasks = TaskService(session).list_tasks(status_filter=status_filter, skip=skip, limit=limit)
    return [TaskResponse.model_validate(task) for task in tasks]


@router.get("/{task_id}", response_model=TaskResponse)
def get_task(task_id: int, session: SessionDep) -> TaskResponse:
    """Recupera uma tarefa por id."""

    task = TaskService(session).get_by_id(task_id)
    return TaskResponse.model_validate(task)


@router.patch("/{task_id}", response_model=TaskResponse)
def update_task(task_id: int, payload: TaskUpdate, session: SessionDep) -> TaskResponse:
    """Atualiza parcialmente uma tarefa."""

    task = TaskService(session).update(task_id=task_id, payload=payload)
    return TaskResponse.model_validate(task)


@router.patch("/{task_id}/complete", response_model=TaskResponse)
def complete_task(task_id: int, session: SessionDep) -> TaskResponse:
    """Marca a tarefa como concluída."""

    task = TaskService(session).mark_completed(task_id)
    return TaskResponse.model_validate(task)


@router.delete("/{task_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_task(task_id: int, session: SessionDep) -> Response:
    """Exclui uma tarefa."""

    TaskService(session).delete(task_id)
    return Response(status_code=status.HTTP_204_NO_CONTENT)
