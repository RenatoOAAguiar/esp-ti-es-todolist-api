"""Camada de serviço com regras de negócio para tarefas."""


from fastapi import HTTPException, status
from sqlalchemy import select
from sqlalchemy.orm import Session

from app.db.models import Task
from app.schemas.task import TaskCreate, TaskStatus, TaskUpdate


class TaskService:
    """Encapsula operações de negócio de tarefas."""

    def __init__(self, session: Session) -> None:
        self.session = session

    def create(self, payload: TaskCreate) -> Task:
        """Cria e persiste uma nova tarefa."""

        task = Task(title=payload.title, description=payload.description)
        self.session.add(task)
        self.session.commit()
        self.session.refresh(task)
        return task

    def list_tasks(self, status_filter: TaskStatus | None, skip: int, limit: int) -> list[Task]:
        """Lista tarefas com suporte a filtro por status e paginação."""

        query = select(Task)
        if status_filter == TaskStatus.completed:
            query = query.where(Task.is_completed.is_(True))
        elif status_filter == TaskStatus.pending:
            query = query.where(Task.is_completed.is_(False))

        query = query.offset(skip).limit(limit).order_by(Task.id)
        return list(self.session.scalars(query).all())

    def get_by_id(self, task_id: int) -> Task:
        """Busca tarefa por identificador ou lança 404."""

        task = self.session.get(Task, task_id)
        if not task:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail=f"Tarefa {task_id} não encontrada.",
            )
        return task

    def update(self, task_id: int, payload: TaskUpdate) -> Task:
        """Atualiza uma tarefa parcialmente."""

        task = self.get_by_id(task_id)
        updates = payload.model_dump(exclude_unset=True)
        for field, value in updates.items():
            setattr(task, field, value)

        self.session.add(task)
        self.session.commit()
        self.session.refresh(task)
        return task

    def mark_completed(self, task_id: int) -> Task:
        """Marca uma tarefa como concluída."""

        task = self.get_by_id(task_id)
        task.mark_completed()
        self.session.add(task)
        self.session.commit()
        self.session.refresh(task)
        return task

    def delete(self, task_id: int) -> None:
        """Remove uma tarefa do banco de dados."""

        task = self.get_by_id(task_id)
        self.session.delete(task)
        self.session.commit()
