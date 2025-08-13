from __future__ import annotations

from fastapi import APIRouter, Depends, Header, HTTPException, status
from pydantic import BaseModel
from sqlalchemy.ext.asyncio import AsyncSession
from lingualoop_backend.application.services.auth_service import AuthService
from lingualoop_backend.adapter.persistence.repositories.user_repository import SqlAlchemyUserRepository
from lingualoop_backend.presentation.dependencies.deps import get_session
from jose import jwt, JWTError
from lingualoop_backend.config import get_settings

router = APIRouter(prefix="/auth", tags=["auth"])


class OAuthCallbackPayload(BaseModel):
    provider: str
    email: str
    name: str | None = None


@router.get("/{provider}")
async def auth_start(provider: str):
    # 스텁: 실제에서는 OAuth consent URL 반환
    return {"provider": provider, "auth_url": f"https://auth.example.com/{provider}"}


@router.post("/{provider}/callback")
async def auth_callback(provider: str, payload: OAuthCallbackPayload, session: AsyncSession = Depends(get_session)):
    service = AuthService(SqlAlchemyUserRepository(session))
    result = await service.process_oauth_callback(provider=provider, email=payload.email, name=payload.name)
    return result


def parse_bearer_token(authorization: str | None) -> str | None:
    if not authorization:
        return None
    parts = authorization.split()
    if len(parts) == 2 and parts[0].lower() == "bearer":
        return parts[1]
    return None


@router.get("/me")
async def get_me(
    authorization: str | None = Header(default=None),
    session: AsyncSession = Depends(get_session),
):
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
    service = AuthService(SqlAlchemyUserRepository(session))
    user = await service.get_current_user(user_id=sub)
    if not user:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="User not found")
    return user


@router.post("/logout")
async def logout():
    # JWT는 서버 세션 상태가 없으므로 클라이언트 토큰 삭제 유도만 수행
    return {"status": "logged_out"}
