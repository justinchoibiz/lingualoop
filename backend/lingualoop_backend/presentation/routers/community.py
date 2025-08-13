from __future__ import annotations

import uuid
from datetime import datetime, timezone
from typing import Any

from fastapi import APIRouter, Depends, Header, HTTPException, Query
from pydantic import BaseModel
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from lingualoop_backend.adapter.persistence.models import Communitypacks, Userpacks, Packidioms, Idioms
from sqlalchemy import insert, delete, select
from datetime import datetime, timezone
import uuid
from lingualoop_backend.presentation.dependencies.deps import get_session
from lingualoop_backend.presentation.routers.users import get_user_id_from_token


router = APIRouter(prefix="/community", tags=["community"])


@router.get("/packs")
async def list_packs(
    q: str | None = Query(default=None),
    session: AsyncSession = Depends(get_session),
):
    stmt = select(Communitypacks).where(Communitypacks.is_public.is_(True))
    res = await session.execute(stmt)
    rows = res.scalars().all()
    packs: list[dict[str, Any]] = []
    for p in rows:
        if q and q.lower() not in (p.title or "").lower():
            continue
        packs.append(
            {
                "pack_id": p.id,
                "title": p.title,
                "description": p.description,
                "price": p.price,
                "is_public": p.is_public,
            }
        )
    return {"packs": packs}


class CreatePackPayload(BaseModel):
    title: str
    description: str | None = None
    is_public: bool = True


@router.post("/packs")
async def create_pack(
    payload: CreatePackPayload,
    authorization: str | None = Header(default=None),
    session: AsyncSession = Depends(get_session),
):
    user_id = get_user_id_from_token(authorization)
    pid = str(uuid.uuid4())
    pack = Communitypacks(
        id=pid,
        creator_id=user_id,
        title=payload.title,
        description=payload.description,
        price=0.0,
        is_public=payload.is_public,
    )
    session.add(pack)
    await session.commit()
    return {"pack_id": pid}


@router.get("/packs/{pack_id}")
async def get_pack(pack_id: str, session: AsyncSession = Depends(get_session)):
    res = await session.execute(select(Communitypacks).where(Communitypacks.id == pack_id))
    pack = res.scalar_one_or_none()
    if not pack:
        raise HTTPException(status_code=404, detail="Pack not found")
    res2 = await session.execute(select(Packidioms, Idioms).join(Idioms, Idioms.id == Packidioms.idiom_id).where(Packidioms.pack_id == pack_id))
    idioms = [
        {"idiom_id": i.id, "text": i.text, "formality": i.formality}
        for _, i in res2.all()
    ]
    return {
        "pack_id": pack.id,
        "title": pack.title,
        "description": pack.description,
        "price": pack.price,
        "is_public": pack.is_public,
        "idioms": idioms,
    }


@router.post("/packs/{pack_id}/subscribe")
async def subscribe_pack(
    pack_id: str,
    authorization: str | None = Header(default=None),
    session: AsyncSession = Depends(get_session),
):
    user_id = get_user_id_from_token(authorization)
    up = Userpacks(id=str(uuid.uuid4()), user_id=user_id, pack_id=pack_id, subscribed_at=datetime.now(timezone.utc))
    session.add(up)
    await session.commit()
    return {"status": "subscribed"}


class PackIdiomPayload(BaseModel):
    idiom_id: str


@router.post("/packs/{pack_id}/idioms")
async def add_idiom_to_pack(pack_id: str, payload: PackIdiomPayload, session: AsyncSession = Depends(get_session)):
    await session.execute(insert(Packidioms).values(pack_id=pack_id, idiom_id=payload.idiom_id))
    await session.commit()
    return {"status": "added"}


@router.delete("/packs/{pack_id}/idioms/{idiom_id}")
async def remove_idiom_from_pack(pack_id: str, idiom_id: str, session: AsyncSession = Depends(get_session)):
    await session.execute(delete(Packidioms).where(Packidioms.pack_id == pack_id, Packidioms.idiom_id == idiom_id))
    await session.commit()
    return {"status": "removed"}


@router.post("/packs/{pack_id}/import-to-workspace")
async def import_pack_to_workspace(
    pack_id: str,
    workspace_id: str,
    authorization: str | None = Header(default=None),
    session: AsyncSession = Depends(get_session),
):
    # copy pack idioms to target workspace and seed review items for current user
    user_id = get_user_id_from_token(authorization)
    res = await session.execute(select(Packidioms.idiom_id).where(Packidioms.pack_id == pack_id))
    idiom_ids = [row[0] for row in res.all()]
    if not idiom_ids:
        return {"imported": 0}
    idioms_res = await session.execute(select(Idioms).where(Idioms.id.in_(idiom_ids)))
    now = datetime.now(timezone.utc)
    count = 0
    for src in idioms_res.scalars().all():
        new_id = str(uuid.uuid4())
        session.add(
            Idioms(
                id=new_id,
                workspace_id=workspace_id,
                text=src.text,
                formality=src.formality,
                audio_url=src.audio_url,
                created_at=now,
            )
        )
        session.add(
            # create review item due now
            Reviewitems(
                id=str(uuid.uuid4()),
                user_id=user_id,
                idiom_id=new_id,
                srs_level=0,
                next_review_at=now,
                last_reviewed_at=None,
                is_archived=False,
            )
        )
        count += 1
    await session.commit()
    return {"imported": count}


