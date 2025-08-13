from __future__ import annotations

from fastapi import APIRouter, Depends, Header, HTTPException, status
from pydantic import BaseModel
from sqlalchemy.ext.asyncio import AsyncSession
from jose import jwt, JWTError

from lingualoop_backend.application.services.auth_service import AuthService
from lingualoop_backend.adapter.persistence.repositories.user_repository import (
    SqlAlchemyUserRepository,
)
from lingualoop_backend.presentation.dependencies.deps import get_session
from lingualoop_backend.config import get_settings


router = APIRouter(prefix="/users", tags=["users"])


def parse_bearer_token(authorization: str | None) -> str | None:
    if not authorization:
        return None
    parts = authorization.split()
    if len(parts) == 2 and parts[0].lower() == "bearer":
        return parts[1]
    return None


def get_user_id_from_token(authorization: str | None) -> str:
    token = parse_bearer_token(authorization)
    if not token:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Not authenticated")
    settings = get_settings()
    try:
        payload = jwt.decode(token, settings.jwt_secret_key, algorithms=[settings.jwt_algorithm])
        sub = payload.get("sub")
    except JWTError:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Invalid token")
    if not sub:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Invalid subject")
    return sub  # user_id


@router.get("/me")
async def get_me(
    authorization: str | None = Header(default=None),
    session: AsyncSession = Depends(get_session),
):
    user_id = get_user_id_from_token(authorization)
    service = AuthService(SqlAlchemyUserRepository(session))
    user = await service.get_current_user(user_id=user_id)
    if not user:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="User not found")
    return user


class UpdateProfilePayload(BaseModel):
    name: str | None = None


@router.put("/me")
async def update_profile(
    payload: UpdateProfilePayload,
    authorization: str | None = Header(default=None),
    session: AsyncSession = Depends(get_session),
):
    user_id = get_user_id_from_token(authorization)
    service = AuthService(SqlAlchemyUserRepository(session))
    user = await service.update_profile(user_id=user_id, name=payload.name)
    return user


class UpdateSettingsPayload(BaseModel):
    srs_profile_id: str | None = None


@router.put("/me/settings")
async def update_settings(
    payload: UpdateSettingsPayload,
    authorization: str | None = Header(default=None),
    session: AsyncSession = Depends(get_session),
):
    user_id = get_user_id_from_token(authorization)
    service = AuthService(SqlAlchemyUserRepository(session))
    user = await service.update_settings(user_id=user_id, srs_profile_id=payload.srs_profile_id)
    return user


