"""Configurações centrais da aplicação."""

from pydantic import Field
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    """Representa as configurações da aplicação carregadas do ambiente."""

    app_name: str = Field(default="To-Do API")
    app_version: str = Field(default="0.1.0")
    database_url: str = Field(default="sqlite:///./todo.db")
    debug: bool = Field(default=False)

    model_config = SettingsConfigDict(env_file=".env", env_prefix="TODO_API_")


settings = Settings()
