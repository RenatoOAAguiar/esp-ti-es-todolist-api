"""Schemas Pydantic para transporte de dados de tarefas."""

from datetime import datetime
from enum import StrEnum

from pydantic import BaseModel, ConfigDict, Field


class TaskStatus(StrEnum):
    """Valores aceitos para filtro por status."""

    pending = "pending"
    completed = "completed"


class TaskBase(BaseModel):
    """Campos compartilhados entre os schemas de tarefa."""

    title: str = Field(..., min_length=3, max_length=120, examples=["Estudar FastAPI"])
    description: str | None = Field(default=None, max_length=500)


class TaskCreate(TaskBase):
    """Payload para criação de tarefa."""


class TaskUpdate(BaseModel):
    """Payload para atualização parcial de tarefa."""

    title: str | None = Field(default=None, min_length=3, max_length=120)
    description: str | None = Field(default=None, max_length=500)
    is_completed: bool | None = None


class TaskResponse(TaskBase):
    """Payload de resposta para tarefa persistida."""

    id: int
    is_completed: bool
    created_at: datetime
    updated_at: datetime

    model_config = ConfigDict(from_attributes=True)
