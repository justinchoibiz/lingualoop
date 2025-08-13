from __future__ import annotations

from datetime import datetime, timedelta, timezone
from typing import Any
from jose import jwt
from lingualoop_backend.config import get_settings

_settings = get_settings()


def create_access_token(subject: str, expires_minutes: int | None = None, extra_claims: dict[str, Any] | None = None) -> str:
    if expires_minutes is None:
        expires_minutes = _settings.access_token_expire_minutes
    to_encode: dict[str, Any] = {"sub": subject}
    if extra_claims:
        to_encode.update(extra_claims)
    expire = datetime.now(timezone.utc) + timedelta(minutes=expires_minutes)
    to_encode.update({"exp": expire})
    return jwt.encode(to_encode, _settings.jwt_secret_key, algorithm=_settings.jwt_algorithm)
