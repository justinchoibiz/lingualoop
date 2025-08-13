from __future__ import annotations

from fastapi import APIRouter, Depends, Header
from pydantic import BaseModel
from sqlalchemy import update
from sqlalchemy.ext.asyncio import AsyncSession

from lingualoop_backend.adapter.persistence.models import Users
from lingualoop_backend.presentation.dependencies.deps import get_session
from lingualoop_backend.presentation.routers.users import get_user_id_from_token


router = APIRouter(prefix="/settings", tags=["settings"])


class NotionSettingsPayload(BaseModel):
    notion_api_key: str
    notion_database_id: str


@router.put("/integrations/notion")
async def update_notion_settings(
    payload: NotionSettingsPayload,
    authorization: str | None = Header(default=None),
    session: AsyncSession = Depends(get_session),
):
    # 스텁: Users.features JSON 등에 저장한다고 가정할 수 있지만, 간단히 name 필드에 마킹
    user_id = get_user_id_from_token(authorization)
    await session.execute(update(Users).where(Users.id == user_id).values(name=f"Notion Linked: {payload.notion_database_id}"))
    await session.commit()
    return {"status": "ok"}


