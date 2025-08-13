from __future__ import annotations

from fastapi import APIRouter, Depends, Header, HTTPException, status, UploadFile, File, Form
from pydantic import BaseModel
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from lingualoop_backend.presentation.dependencies.deps import get_session
from lingualoop_backend.presentation.routers.users import get_user_id_from_token
from lingualoop_backend.adapter.persistence.models import Users, Memberships

router = APIRouter(prefix="/ai", tags=["ai"], include_in_schema=True)


class GenerateExamplesPayload(BaseModel):
    idiom_text: str
    target_language: str = "en"


@router.post("/generate-examples")
async def generate_examples(
    payload: GenerateExamplesPayload,
    authorization: str | None = Header(default=None),
    session: AsyncSession = Depends(get_session),
):
    # Premium guard (example): require membership tier_name == 'premium'
    user_id = get_user_id_from_token(authorization)
    user = (await session.execute(select(Users).where(Users.id == user_id))).scalar_one()
    if user.membership_id:
        m = (await session.execute(select(Memberships).where(Memberships.id == user.membership_id))).scalar_one_or_none()
        if not m or (m and m.tier_name.lower() != "premium"):
            raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail="Premium required")
    else:
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail="Premium required")
    # 스텁 구현: 실제로는 LLM 연동
    examples = [
        f"Example 1 using {payload.idiom_text}",
        f"Example 2 using {payload.idiom_text}",
    ]
    return {"examples": examples, "language": payload.target_language}


class DiscoverPayload(BaseModel):
    text: str | None = None
    url: str | None = None


@router.post("/discover-idioms")
async def discover_idioms(payload: DiscoverPayload):
    # 스텁: 단어 길이 기준으로 임의 추출
    source = payload.text or ""
    tokens = [t.strip(".,!?") for t in source.split()]
    idioms = [t for t in tokens if len(t) > 6][:5]
    return {"idioms": idioms}


@router.post("/coach-pronunciation")
async def coach_pronunciation(
    file: UploadFile = File(...),
    phrase: str = Form("")
):
    # 스텁: 파일 수신 확인 및 임의 점수 반환
    size = 0
    while True:
        chunk = await file.read(8192)
        if not chunk:
            break
        size += len(chunk)
    score = 0.85  # dummy
    feedback = "발음이 전반적으로 정확합니다. 강세를 조금 더 또렷하게!"
    return {"bytes": size, "phrase": phrase, "score": score, "feedback": feedback}


