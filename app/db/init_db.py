"""Inicialização do esquema de banco e seed opcional."""

from sqlalchemy import select
from sqlalchemy.orm import Session

from app.db.base import Base
from app.db.models import Task
from app.db.session import engine

DEFAULT_TASKS = [
    {
        "title": "Configurar ambiente com uv",
        "description": "Instalar dependências e validar execução local.",
    },
    {
        "title": "Implementar endpoints principais",
        "description": "Criar CRUD com FastAPI seguindo padrão RESTful.",
    },
]


def create_tables() -> None:
    """Cria o esquema do banco de dados."""

    Base.metadata.create_all(bind=engine)


def seed_data(session: Session) -> None:
    """Insere dados iniciais apenas quando a tabela estiver vazia."""

    has_data = session.scalar(select(Task.id).limit(1)) is not None
    if has_data:
        return

    session.add_all(Task(**task) for task in DEFAULT_TASKS)
    session.commit()
