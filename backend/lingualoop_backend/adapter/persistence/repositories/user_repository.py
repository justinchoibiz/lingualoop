from __future__ import annotations

from datetime import datetime, timezone
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession
from lingualoop_backend.application.interfaces.user_repository import UserRepository
from lingualoop_backend.domain.models import User
from lingualoop_backend.adapter.persistence.models import Users


class SqlAlchemyUserRepository(UserRepository):
    def __init__(self, session: AsyncSession):
        self._session = session

    def _to_domain_user(self, entity: Users) -> User:
        return User(
            user_id=entity.id,
            email=entity.email,
            name=entity.name,
            auth_provider=entity.auth_provider,
            xp=entity.xp,
            level=entity.level,
            streak=entity.streak,
            membership_id=entity.membership_id,
            srs_profile_id=entity.srs_profile_id,
            created_at=entity.created_at,
        )

    async def get_by_email(self, email: str) -> User | None:
        stmt = select(Users).where(Users.email == email)
        res = await self._session.execute(stmt)
        row = res.scalar_one_or_none()
        return self._to_domain_user(row) if row else None

    async def get_by_id(self, user_id: str) -> User | None:
        stmt = select(Users).where(Users.id == user_id)
        res = await self._session.execute(stmt)
        row = res.scalar_one_or_none()
        return self._to_domain_user(row) if row else None

    async def update_profile(self, *, user_id: str, name: str | None) -> User:
        stmt = select(Users).where(Users.id == user_id)
        res = await self._session.execute(stmt)
        entity = res.scalar_one_or_none()
        if entity is None:
            raise ValueError("User not found")
        entity.name = name
        await self._session.commit()
        await self._session.refresh(entity)
        return self._to_domain_user(entity)

    async def update_settings(self, *, user_id: str, srs_profile_id: str | None) -> User:
        stmt = select(Users).where(Users.id == user_id)
        res = await self._session.execute(stmt)
        entity = res.scalar_one_or_none()
        if entity is None:
            raise ValueError("User not found")
        entity.srs_profile_id = srs_profile_id
        await self._session.commit()
        await self._session.refresh(entity)
        return self._to_domain_user(entity)

    async def upsert_from_oauth(self, *, user_id: str, email: str, name: str | None, provider: str) -> User:
        stmt = select(Users).where(Users.id == user_id)
        res = await self._session.execute(stmt)
        entity = res.scalar_one_or_none()
        if entity is None:
            entity = Users(
                id=user_id,
                email=email,
                name=name,
                auth_provider=provider,
                created_at=datetime.now(timezone.utc),
            )
            self._session.add(entity)
        else:
            entity.email = email
            entity.name = name
            entity.auth_provider = provider
        await self._session.commit()
        await self._session.refresh(entity)
        return self._to_domain_user(entity)
