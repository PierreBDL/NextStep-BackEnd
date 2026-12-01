from collections.abc import AsyncGenerator
from contextlib import asynccontextmanager

from fastapi import FastAPI, status
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy import text

import app.models  # noqa: F401  (enregistre les modèles pour create_all)
from app.core.config import settings
from app.core.deps import DbSession
from app.database import Base, engine
from app.routers import auth


@asynccontextmanager
async def lifespan(app: FastAPI) -> AsyncGenerator[None, None]:
    """Crée les tables au démarrage, ferme la connexion à l'arrêt."""

    # créer les tables si elles n'existent pas
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)
    yield

    # fermer les connexions à l'arrêt
    await engine.dispose()


app = FastAPI(title="API NextStep", version="1.0", lifespan=lifespan)

# autoriser le front React à appeler l'API
app.add_middleware(
    CORSMiddleware,
    allow_origins=[settings.front_url],
    allow_credentials=True,
    allow_methods=["GET", "POST", "PATCH", "DELETE", "PUT"],
    allow_headers=["Authorization", "Content-Type"],
)

app.include_router(auth.router)


@app.get(
    "/health",
    tags=["healthcheck"],
    summary="Perform a Health Check",
    response_description="Return HTTP Status Code 200 (OK)",
    status_code=status.HTTP_200_OK,
)
async def health(db: DbSession):
    await db.execute(text("SELECT 1"))
    return {"status": "ok", "database": "ok"}
