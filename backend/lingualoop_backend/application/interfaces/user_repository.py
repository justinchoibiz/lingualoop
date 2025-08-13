from __future__ import annotations

from abc import ABC, abstractmethod
from lingualoop_backend.domain.models import User


class UserRepository(ABC):
	@abstractmethod
	async def get_by_email(self, email: str) -> User | None: ...

	@abstractmethod
	async def get_by_id(self, user_id: str) -> User | None: ...

	@abstractmethod
	async def update_profile(self, *, user_id: str, name: str | None) -> User: ...

	@abstractmethod
	async def update_settings(self, *, user_id: str, srs_profile_id: str | None) -> User: ...

	@abstractmethod
	async def upsert_from_oauth(self, *, user_id: str, email: str, name: str | None, provider: str) -> User: ...
