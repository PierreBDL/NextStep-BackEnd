"""Database connection."""

from sqlalchemy.ext.asyncio import create_async_engine, async_sessionmaker, AsyncSession
from sqlalchemy.orm import DeclarativeBase
from collections.abc import AsyncGenerator
from app.core.config import settings

# database engine
engine = create_async_engine(settings.database_url)

# session factory
SessionLocal = async_sessionmaker(bind=engine, expire_on_commit=False)

# Open a database session
async def get_db() -> AsyncGenerator[AsyncSession, None]:
    """Provide one session per request."""
    async with SessionLocal() as db:
        yield db


class Base(DeclarativeBase):
    """Base class for models."""
    pass