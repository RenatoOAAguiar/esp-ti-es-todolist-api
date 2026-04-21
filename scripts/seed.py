"""Script de seed para popular tarefas iniciais."""

from app.db.init_db import create_tables, seed_data
from app.db.session import SessionLocal


def main() -> None:
    """Executa criação de tabelas e seed inicial."""

    create_tables()
    with SessionLocal() as session:
        seed_data(session)


if __name__ == "__main__":
    main()
