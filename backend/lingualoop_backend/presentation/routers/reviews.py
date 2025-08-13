from __future__ import annotations

from datetime import datetime, timedelta, timezone
import random
from fastapi import APIRouter, Depends, Header
from pydantic import BaseModel
from sqlalchemy import select, update
from sqlalchemy.ext.asyncio import AsyncSession

from lingualoop_backend.adapter.persistence.models import Reviewitems, Idioms
from lingualoop_backend.presentation.dependencies.deps import get_session
from lingualoop_backend.presentation.routers.users import get_user_id_from_token


router = APIRouter(prefix="/reviews", tags=["reviews"])

_SESSIONS: dict[str, dict[str, int]] = {}

@router.get("/queue")
async def get_queue(authorization: str | None = Header(default=None), session: AsyncSession = Depends(get_session)):
    user_id = get_user_id_from_token(authorization)
    now = datetime.now(timezone.utc)
    res = await session.execute(
        select(Reviewitems, Idioms)
        .join(Idioms, Idioms.id == Reviewitems.idiom_id)
        .where(Reviewitems.user_id == user_id, Reviewitems.is_archived.is_(False), Reviewitems.next_review_at <= now)
        .order_by(Reviewitems.next_review_at.asc())
    )
    items = []
    for ri, idiom in res.all():
        items.append(
            {
                "review_item_id": ri.id,
                "srs_level": ri.srs_level,
                "next_review_at": ri.next_review_at,
                "idiom": {"id": idiom.id, "text": idiom.text, "formality": idiom.formality},
            }
        )
    return {"items": items}


class StartSessionPayload(BaseModel):
    limit: int | None = 10


@router.post("/sessions")
async def start_session(
    payload: StartSessionPayload,
    authorization: str | None = Header(default=None),
    session: AsyncSession = Depends(get_session),
):
    # 간단 세션 토큰 발급 및 진행률 상태 포함
    queue = await get_queue(authorization, session)
    items = queue.get("items", [])[: (payload.limit or 10)]
    session_id = f"sess-{int(datetime.now(timezone.utc).timestamp())}"
    _SESSIONS[session_id] = {"total": len(items), "answered": 0}
    return {"session_id": session_id, "progress": {"total": len(items), "answered": 0}, "items": items}


@router.get("/sessions/{item_id}/choices")
async def get_choices(item_id: str, session: AsyncSession = Depends(get_session)):
    # 현재 항목의 정답 + 랜덤 오답 3개 반환
    res = await session.execute(select(Reviewitems, Idioms).join(Idioms, Idioms.id == Reviewitems.idiom_id).where(Reviewitems.id == item_id))
    row = res.first()
    if not row:
        return {"choices": []}
    _, ans = row
    others_res = await session.execute(select(Idioms).where(Idioms.id != ans.id).limit(50))
    others = [i.text for i in others_res.scalars().all()]
    random.shuffle(others)
    distractors = others[:3]
    choices = [ans.text, *distractors]
    random.shuffle(choices)
    return {"choices": choices, "answer": ans.text}


class UpdateProgressPayload(BaseModel):
    answered_delta: int | None = 1
    answered: int | None = None


@router.get("/sessions/{session_id}")
async def get_session_progress(session_id: str):
    return {"session_id": session_id, "progress": _SESSIONS.get(session_id, {"total": 0, "answered": 0})}


@router.put("/sessions/{session_id}/progress")
async def update_session_progress(session_id: str, payload: UpdateProgressPayload):
    cur = _SESSIONS.get(session_id)
    if not cur:
        cur = {"total": 0, "answered": 0}
        _SESSIONS[session_id] = cur
    if payload.answered is not None:
        cur["answered"] = max(0, min(cur.get("total", 0), payload.answered))
    else:
        cur["answered"] = max(0, min(cur.get("total", 0), cur.get("answered", 0) + (payload.answered_delta or 0)))
    return {"session_id": session_id, "progress": cur}


class SubmitAnswerPayload(BaseModel):
    correct: bool


@router.post("/sessions/{item_id}/answer")
async def submit_answer(item_id: str, payload: SubmitAnswerPayload, session: AsyncSession = Depends(get_session)):
    # 매우 단순화된 SRS: 정답이면 레벨 +1, 오답이면 0으로 초기화. 다음 리뷰는 레벨 기반 2**레벨 일 뒤
    res = await session.execute(select(Reviewitems).where(Reviewitems.id == item_id))
    ri = res.scalar_one()
    new_level = ri.srs_level + 1 if payload.correct else 0
    days = 2 ** new_level
    next_time = datetime.now(timezone.utc) + timedelta(days=days)
    await session.execute(
        update(Reviewitems)
        .where(Reviewitems.id == item_id)
        .values(srs_level=new_level, last_reviewed_at=datetime.now(timezone.utc), next_review_at=next_time)
    )
    await session.commit()
    return {"status": "ok", "srs_level": new_level, "next_review_at": next_time}


class UpdateReviewItemPayload(BaseModel):
    srs_level: int | None = None
    next_review_at: datetime | None = None
    is_archived: bool | None = None


@router.put("/items/{item_id}")
async def update_review_item(item_id: str, payload: UpdateReviewItemPayload, session: AsyncSession = Depends(get_session)):
    values = {k: v for k, v in payload.model_dump(exclude_none=True).items()}
    if values:
        await session.execute(update(Reviewitems).where(Reviewitems.id == item_id).values(**values))
        await session.commit()
    return {"status": "updated"}


