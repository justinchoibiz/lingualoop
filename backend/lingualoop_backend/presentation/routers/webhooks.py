from __future__ import annotations

from fastapi import APIRouter
from pydantic import BaseModel

router = APIRouter(prefix="/webhooks", tags=["webhooks"])


class NotionWebhookPayload(BaseModel):
    data: dict


@router.post("/notion")
async def notion_webhook(payload: NotionWebhookPayload):
    # 스텁: 수신 데이터 로깅/검증 위치
    return {"received": True, "size": len(payload.data)}


