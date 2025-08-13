from __future__ import annotations

import uuid
from lingualoop_backend.application.interfaces.user_repository import UserRepository
from lingualoop_backend.security.jwt import create_access_token
from lingualoop_backend.domain.models import User


class AuthService:
    def __init__(self, user_repository: UserRepository):
        self._user_repository = user_repository

    async def process_oauth_callback(self, *, provider: str, email: str, name: str | None) -> dict:
        # NOTE: 실제 구현에서는 provider별 토큰 검증이 필요. 여기서는 dev용으로 단순화.
        user_id = str(uuid.uuid5(uuid.NAMESPACE_DNS, f"{provider}:{email}"))
        user = await self._user_repository.upsert_from_oauth(user_id=user_id, email=email, name=name, provider=provider)
        token = create_access_token(subject=user.user_id)
        return {"access_token": token, "token_type": "bearer", "user": user.model_dump()}

    async def get_current_user(self, user_id: str) -> User | None:
        return await self._user_repository.get_by_id(user_id)

    async def update_profile(self, *, user_id: str, name: str | None) -> User:
        return await self._user_repository.update_profile(user_id=user_id, name=name)

    async def update_settings(self, *, user_id: str, srs_profile_id: str | None) -> User:
        return await self._user_repository.update_settings(user_id=user_id, srs_profile_id=srs_profile_id)
