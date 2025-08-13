from __future__ import annotations

from fastapi import APIRouter, Depends, Header
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import update
from sqlalchemy.ext.asyncio import AsyncSession

from lingualoop_backend.adapter.persistence.models import Users, Memberships
from lingualoop_backend.presentation.dependencies.deps import get_session
from lingualoop_backend.presentation.routers.users import get_user_id_from_token


router = APIRouter(prefix="/membership", tags=["membership"])


@router.get("")
async def get_membership(authorization: str | None = Header(default=None), session: AsyncSession = Depends(get_session)):
    user_id = get_user_id_from_token(authorization)
    user = (await session.execute(select(Users).where(Users.id == user_id))).scalar_one()
    tier = None
    if user.membership_id:
        m = (await session.execute(select(Memberships).where(Memberships.id == user.membership_id))).scalar_one_or_none()
        if m:
            tier = {"membership_id": m.id, "tier_name": m.tier_name, "features": m.features}
    return {"tier": tier or {"tier_name": "free"}}


@router.post("/upgrade")
async def upgrade_to_premium(
    authorization: str | None = Header(default=None),
    session: AsyncSession = Depends(get_session),
):
    """Stub endpoint to upgrade current user to Premium tier."""
    user_id = get_user_id_from_token(authorization)
    # Ensure premium membership exists
    res = await session.execute(select(Memberships).where(Memberships.tier_name == "premium"))
    premium = res.scalar_one_or_none()
    if not premium:
        premium = Memberships(id="premium", tier_name="premium", features={"ai": True})
        session.add(premium)
        await session.commit()
    # Assign to user
    await session.execute(update(Users).where(Users.id == user_id).set({Users.membership_id: premium.id}))
    await session.commit()
    return {"status": "upgraded", "membership_id": premium.id}


