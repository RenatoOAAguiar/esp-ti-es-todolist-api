# To-Do List API (FastAPI + SQLite)

Micro API RESTful para gerenciamento de tarefas, com operações CRUD, marcação de conclusão e filtro por status.

## Stack

- Python `>=3.14`
- FastAPI
- SQLAlchemy 2.x (ORM)
- Pydantic 2.x
- SQLite
- pytest (testes unitários de serviço e controladores)
- `uv` para gestão de ambiente/dependências

## Arquitetura

- `app/main.py`: inicialização da aplicação e lifecycle
- `app/core/config.py`: configurações via ambiente
- `app/db/`: base ORM, sessão, modelos e bootstrap do banco
- `app/schemas/`: contratos de entrada/saída com Pydantic
- `app/services/`: regras de negócio
- `app/api/routes/`: controladores REST
- `scripts/seed.py`: script de seed opcional
- `tests/`: suíte de testes unitários

## Pré-requisitos

1. Python 3.14+
2. [`uv`](https://docs.astral.sh/uv/)

## Como executar

1. Criar ambiente e instalar dependências:

```bash
uv venv
uv sync --extra dev
```

2. Subir a API:

```bash
uv run uvicorn app.main:app --reload
```

Opcionalmente, use automação com `Makefile`:

```bash
make install-dev
make run
```

3. Acessar documentação interativa:

- Swagger UI: `http://127.0.0.1:8000/api/docs`
- ReDoc: `http://127.0.0.1:8000/api/redoc`

## Variáveis de ambiente

Prefixo: `TODO_API_`

- `TODO_API_DATABASE_URL` (default: `sqlite:///./todo.db`)
- `TODO_API_DEBUG` (default: `false`)
- `TODO_API_APP_NAME` (default: `To-Do API`)
- `TODO_API_APP_VERSION` (default: `0.1.0`)

Exemplo:

```bash
TODO_API_DATABASE_URL=sqlite:///./todo.db
TODO_API_DEBUG=false
```

## Seed de dados

Para inserir tarefas iniciais (somente se a tabela estiver vazia):

```bash
uv run python scripts/seed.py
```

## Endpoints

Base URL: `/api/v1`

- `POST /tasks`: cria tarefa
- `GET /tasks`: lista tarefas (`status=pending|completed`, `skip`, `limit`)
- `GET /tasks/{task_id}`: busca por id
- `PATCH /tasks/{task_id}`: atualização parcial
- `PATCH /tasks/{task_id}/complete`: marca como concluída
- `DELETE /tasks/{task_id}`: remove tarefa
- `GET /health`: healthcheck
- `GET /api/documentation`: catálogo de links de documentação
- `GET /api/openapi.json`: especificação OpenAPI
- `GET /api/docs`: Swagger UI
- `GET /api/redoc`: ReDoc

## Exemplo de payload

Criação:

```json
{
  "title": "Estudar FastAPI",
  "description": "Revisar rotas e validações"
}
```

Atualização parcial:

```json
{
  "title": "Estudar FastAPI e SQLAlchemy",
  "is_completed": true
}
```

## Testes

Executar testes unitários e cobertura:

```bash
uv run pytest
```

A suíte cobre:

- Camada de serviço (`tests/test_task_service.py`)
- Camada de controladores (`tests/test_tasks_api.py`)

## Automação com Makefile

Targets disponíveis:

- `make help`: lista todos os comandos
- `make install`: instala dependências de runtime
- `make install-dev`: instala dependências de desenvolvimento
- `make run`: inicia API com reload
- `make run-prod`: inicia API sem reload
- `make lint`: executa validações com ruff
- `make format`: aplica correções automáticas de lint
- `make test`: executa testes rápidos
- `make test-cov`: executa testes com cobertura
- `make seed`: executa seed de dados
- `make check`: executa `lint` + `test`
- `make clean`: remove caches e arquivos locais (`todo.db`, `.coverage`)

## Qualidade e robustez adotadas

- Separação por camadas (rota, serviço, persistência, schemas)
- Validações de entrada via Pydantic (tamanho mínimo/máximo e limites)
- Tratamento consistente de não encontrado (`404`)
- Paginação com limites controlados
- Tipagem estática em toda a base
- Docstrings em módulos, classes e funções

## Estrutura de pastas

```text
.
├── app
│   ├── api/routes/tasks.py
│   ├── core/config.py
│   ├── db/{base.py,init_db.py,models.py,session.py}
│   ├── schemas/task.py
│   ├── services/task_service.py
│   └── main.py
├── scripts/seed.py
├── tests/{conftest.py,test_task_service.py,test_tasks_api.py}
└── pyproject.toml
```
