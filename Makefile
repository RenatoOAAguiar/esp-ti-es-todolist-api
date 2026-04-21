PYTHON := python
UV := uv
APP := app.main:app
HOST := 127.0.0.1
PORT := 8000

.PHONY: help install install-dev run run-prod test test-cov lint format check seed clean

help:
	@echo "Targets disponíveis:"
	@echo "  make install      - instala dependências de runtime"
	@echo "  make install-dev  - instala dependências de desenvolvimento"
	@echo "  make run          - inicia API em modo reload"
	@echo "  make run-prod     - inicia API sem reload"
	@echo "  make test         - executa testes"
	@echo "  make test-cov     - executa testes com cobertura"
	@echo "  make lint         - valida estilo e qualidade"
	@echo "  make format       - aplica formatação automática"
	@echo "  make check        - executa lint + testes"
	@echo "  make seed         - cria tabelas e popula seed inicial"
	@echo "  make clean        - remove caches e artefatos locais"

install:
	$(UV) sync

install-dev:
	$(UV) sync --extra dev

run:
	$(UV) run uvicorn $(APP) --host $(HOST) --port $(PORT) --reload

run-prod:
	$(UV) run uvicorn $(APP) --host $(HOST) --port $(PORT)

test:
	$(UV) run pytest -q

test-cov:
	$(UV) run pytest --cov=app --cov-report=term-missing

lint:
	$(UV) run ruff check .

format:
	$(UV) run ruff check . --fix

check: lint test

seed:
	$(UV) run $(PYTHON) scripts/seed.py

clean:
	$(UV) run $(PYTHON) -c "from pathlib import Path; import shutil; [shutil.rmtree(p, ignore_errors=True) for p in ['.pytest_cache','.ruff_cache']]; [shutil.rmtree(p, ignore_errors=True) for p in Path('.').rglob('__pycache__')]; [Path(f).unlink(missing_ok=True) for f in ['.coverage','todo.db']]"
