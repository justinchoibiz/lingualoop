from __future__ import annotations

from fastapi import APIRouter, Depends
from sqlalchemy import select, desc
from sqlalchemy.ext.asyncio import AsyncSession

from lingualoop_backend.adapter.persistence.models import Users
from lingualoop_backend.presentation.dependencies.deps import get_session


router = APIRouter(prefix="/leaderboard", tags=["leaderboard"])


@router.get("")
async def get_leaderboard(session: AsyncSession = Depends(get_session)):
    res = await session.execute(select(Users).order_by(desc(Users.xp), desc(Users.streak)).limit(50))
    rows = res.scalars().all()
    return {
        "ranks": [
            {"user_id": u.id, "name": u.name, "xp": u.xp, "streak": u.streak}
            for u in rows
        ]
    }


