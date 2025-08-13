from __future__ import annotations

import uuid
from datetime import datetime, timezone, timedelta
from typing import Sequence

from sqlalchemy import select, delete, update
from sqlalchemy.ext.asyncio import AsyncSession

from lingualoop_backend.application.interfaces.workspace_repository import WorkspaceRepository
from lingualoop_backend.adapter.persistence.models import (
    Workspaces,
    Idioms,
    Translations,
    Reviewitems,
)


class SqlAlchemyWorkspaceRepository(WorkspaceRepository):
    def __init__(self, session: AsyncSession):
        self._session = session

    async def list_workspaces(self, *, user_id: str) -> Sequence[dict]:
        res = await self._session.execute(
            select(Workspaces).where(Workspaces.user_id == user_id).order_by(Workspaces.created_at.desc())
        )
        rows = res.scalars().all()
        return [
            {
                "workspace_id": r.id,
                "user_id": r.user_id,
                "name": r.name,
                "created_at": r.created_at,
            }
            for r in rows
        ]

    async def create_workspace(self, *, user_id: str, name: str) -> dict:
        wid = str(uuid.uuid4())
        ws = Workspaces(id=wid, user_id=user_id, name=name, created_at=datetime.now(timezone.utc))
        self._session.add(ws)
        await self._session.commit()
        await self._session.refresh(ws)
        return {"workspace_id": ws.id, "user_id": ws.user_id, "name": ws.name, "created_at": ws.created_at}

    async def list_idioms(self, *, workspace_id: str) -> Sequence[dict]:
        res = await self._session.execute(select(Idioms).where(Idioms.workspace_id == workspace_id))
        idioms = res.scalars().all()
        return [
            {
                "idiom_id": i.id,
                "workspace_id": i.workspace_id,
                "text": i.text,
                "formality": i.formality,
                "audio_url": i.audio_url,
                "created_at": i.created_at,
            }
            for i in idioms
        ]

    async def create_idiom(
        self,
        *,
        workspace_id: str,
        text: str,
        formality: str | None,
        audio_url: str | None,
    ) -> dict:
        iid = str(uuid.uuid4())
        idiom = Idioms(
            id=iid,
            workspace_id=workspace_id,
            text=text,
            formality=formality,
            audio_url=audio_url,
            created_at=datetime.now(timezone.utc),
        )
        self._session.add(idiom)
        await self._session.commit()
        await self._session.refresh(idiom)
        return {
            "idiom_id": idiom.id,
            "workspace_id": idiom.workspace_id,
            "text": idiom.text,
            "formality": idiom.formality,
            "audio_url": idiom.audio_url,
            "created_at": idiom.created_at,
        }

    async def update_idiom(self, *, idiom_id: str, data: dict) -> dict:
        await self._session.execute(
            update(Idioms)
            .where(Idioms.id == idiom_id)
            .values({k: v for k, v in data.items() if k in {"text", "formality", "audio_url"}})
        )
        await self._session.commit()
        res = await self._session.execute(select(Idioms).where(Idioms.id == idiom_id))
        idiom = res.scalar_one()
        return {
            "idiom_id": idiom.id,
            "workspace_id": idiom.workspace_id,
            "text": idiom.text,
            "formality": idiom.formality,
            "audio_url": idiom.audio_url,
            "created_at": idiom.created_at,
        }

    async def delete_idiom(self, *, idiom_id: str) -> None:
        await self._session.execute(delete(Translations).where(Translations.idiom_id == idiom_id))
        await self._session.execute(delete(Reviewitems).where(Reviewitems.idiom_id == idiom_id))
        await self._session.execute(delete(Idioms).where(Idioms.id == idiom_id))
        await self._session.commit()

    async def archive_idiom(self, *, idiom_id: str) -> None:
        # For simplicity, mark all review items for this idiom as archived
        await self._session.execute(
            update(Reviewitems).where(Reviewitems.idiom_id == idiom_id).values(is_archived=True)
        )
        await self._session.commit()

    async def list_translations(self, *, idiom_id: str) -> list[dict]:
        res = await self._session.execute(select(Translations).where(Translations.idiom_id == idiom_id))
        rows = res.scalars().all()
        return [
            {"translation_id": t.id, "idiom_id": t.idiom_id, "language_code": t.language_code, "text": t.text}
            for t in rows
        ]

    async def add_translation(self, *, idiom_id: str, language_code: str, text: str) -> dict:
        tid = str(uuid.uuid4())
        tr = Translations(id=tid, idiom_id=idiom_id, language_code=language_code, text=text)
        self._session.add(tr)
        await self._session.commit()
        await self._session.refresh(tr)
        return {"translation_id": tr.id, "idiom_id": tr.idiom_id, "language_code": tr.language_code, "text": tr.text}

    async def delete_translation(self, *, translation_id: str) -> None:
        await self._session.execute(delete(Translations).where(Translations.id == translation_id))
        await self._session.commit()


