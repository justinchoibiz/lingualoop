from __future__ import annotations

from sqlalchemy.ext.asyncio import AsyncEngine, AsyncSession, create_async_engine
from sqlalchemy.orm import sessionmaker
from lingualoop_backend.config import get_settings
from lingualoop_backend.adapter.persistence.models.base import Base


_settings = get_settings()

engine: AsyncEngine = create_async_engine(
	_settings.database_url,
	echo=_settings.debug,
	pool_pre_ping=True,
)

AsyncSessionLocal = sessionmaker(
	bind=engine,
	expire_on_commit=False,
	class_=AsyncSession,
	autoflush=False,
	autocommit=False,
)


async def get_db_session() -> AsyncSession:
	async with AsyncSessionLocal() as session:
		yield session


async def init_models() -> None:
	# For manual schema creation (tests/dev). Prefer Alembic migrations in production.
	async with engine.begin() as conn:
		await conn.run_sync(Base.metadata.create_all)
