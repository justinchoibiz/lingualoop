from __future__ import annotations

from datetime import datetime, timezone
from fastapi import APIRouter, Depends, Header
from sqlalchemy import select, func
from sqlalchemy.ext.asyncio import AsyncSession

from lingualoop_backend.presentation.dependencies.deps import get_session
from lingualoop_backend.presentation.routers.users import get_user_id_from_token
from lingualoop_backend.adapter.persistence.models import Users, Reviewitems, Idioms, Workspaces


router = APIRouter(prefix="/dashboard", tags=["dashboard"])


@router.get("/summary")
async def get_summary(authorization: str | None = Header(default=None), session: AsyncSession = Depends(get_session)):
    user_id = get_user_id_from_token(authorization)
    # user stats
    user_row = (await session.execute(select(Users).where(Users.id == user_id))).scalar_one()
    now = datetime.now(timezone.utc)
    due_count = (
        await session.execute(
            select(func.count(Reviewitems.id)).where(
                Reviewitems.user_id == user_id,
                Reviewitems.is_archived.is_(False),
                Reviewitems.next_review_at <= now,
            )
        )
    ).scalar_one()

    # idiom of the day: deterministic pick by day index
    res = await session.execute(
        select(Idioms.id, Idioms.text)
        .join(Workspaces, Workspaces.id == Idioms.workspace_id)
        .where(Workspaces.user_id == user_id)
        .order_by(Idioms.created_at.asc())
    )
    idioms = res.all()
    idiom_of_day = None
    if idioms:
        idx = int(now.strftime("%j")) % len(idioms)
        idiom_of_day = {"id": idioms[idx][0], "text": idioms[idx][1]}

    return {
        "user": {
            "name": user_row.name,
            "xp": user_row.xp,
            "level": user_row.level,
            "streak": user_row.streak,
        },
        "due_count": due_count,
        "idiom_of_day": idiom_of_day,
    }


