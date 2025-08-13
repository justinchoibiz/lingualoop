from __future__ import annotations

from datetime import datetime
from enum import Enum
from pydantic import BaseModel, Field


class MembershipTier(str, Enum):
	FREE = "free"
	PREMIUM = "premium"


class User(BaseModel):
	user_id: str
	email: str
	name: str | None = None
	auth_provider: str | None = None
	xp: int = 0
	level: int = 1
	streak: int = 0
	membership_id: str | None = None
	srs_profile_id: str | None = None
	created_at: datetime

	class Config:
		from_attributes = True


__all__ = [
	"MembershipTier",
	"User",
]
