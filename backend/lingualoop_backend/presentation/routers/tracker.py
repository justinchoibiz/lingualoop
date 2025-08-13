from __future__ import annotations

from datetime import date
from fastapi import APIRouter, Depends, Header
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from lingualoop_backend.adapter.persistence.models import Habittrackerentries
from lingualoop_backend.presentation.dependencies.deps import get_session
from lingualoop_backend.presentation.routers.users import get_user_id_from_token


router = APIRouter(prefix="/tracker", tags=["tracker"])


@router.get("")
async def get_tracker(authorization: str | None = Header(default=None), session: AsyncSession = Depends(get_session)):
    user_id = get_user_id_from_token(authorization)
    res = await session.execute(select(Habittrackerentries).where(Habittrackerentries.user_id == user_id))
    rows = res.scalars().all()
    return {"entries": [{"date": r.entry_date.isoformat(), "completed": r.completed} for r in rows]}


