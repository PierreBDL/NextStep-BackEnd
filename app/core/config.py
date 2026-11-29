"""Configuration lue depuis le fichier .env."""

from pydantic_settings import BaseSettings, SettingsConfigDict
from sqlalchemy import URL

class Settings(BaseSettings):
    """Variables d'environnement de l'API."""
    # parametre de comment charger le fichier 
    # env_file : recuperer les valeurs du .env en fallback des valeurs systems
    model_config = SettingsConfigDict(env_file=".env", extra="ignore")

    postgres_user: str
    postgres_password: str
    postgres_db: str
    postgres_port: int
    postgres_host: str = "localhost"

    secret_key: str
    algorithm: str = "HS256"
    token_expire_min: int = 30
    front_url: str = "http://localhost:5173"

    @property
    def database_url(self) -> URL:
        return URL.create(
            drivername="postgresql+psycopg",
            username=self.postgres_user,
            password=self.postgres_password,
            host=self.postgres_host,
            port=self.postgres_port,
            database=self.postgres_db,
        )

settings = Settings()