"""Ponto de entrada principal da API."""

from contextlib import asynccontextmanager

from fastapi import FastAPI

from app.api.routes.tasks import router as tasks_router
from app.core.config import settings
from app.db.init_db import create_tables


@asynccontextmanager
async def lifespan(_: FastAPI):
    """Inicializa recursos da aplicação durante startup."""

    create_tables()
    yield


app = FastAPI(
    title=settings.app_name,
    version=settings.app_version,
    debug=settings.debug,
    lifespan=lifespan,
    docs_url="/api/docs",
    redoc_url="/api/redoc",
    openapi_url="/api/openapi.json",
)


@app.get("/health", tags=["health"])
def healthcheck() -> dict[str, str]:
    """Endpoint de healthcheck para monitoramento."""

    return {"status": "ok"}


@app.get("/api/documentation", tags=["docs"])
def documentation_routes() -> dict[str, str]:
    """Retorna os links de documentação da API."""

    return {
        "swagger": "/api/docs",
        "redoc": "/api/redoc",
        "openapi": "/api/openapi.json",
    }


app.include_router(tasks_router, prefix="/api/v1")
