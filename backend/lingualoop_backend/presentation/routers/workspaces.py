from __future__ import annotations

from fastapi import APIRouter, Depends, Header, HTTPException, status
from pydantic import BaseModel
from sqlalchemy.ext.asyncio import AsyncSession

from lingualoop_backend.adapter.persistence.repositories.workspace_repository import (
    SqlAlchemyWorkspaceRepository,
)
from lingualoop_backend.presentation.routers.users import get_user_id_from_token
from lingualoop_backend.presentation.dependencies.deps import get_session


router = APIRouter(prefix="/workspaces", tags=["workspaces"])


@router.get("")
async def list_workspaces(
    authorization: str | None = Header(default=None),
    session: AsyncSession = Depends(get_session),
):
    user_id = get_user_id_from_token(authorization)
    repo = SqlAlchemyWorkspaceRepository(session)
    return await repo.list_workspaces(user_id=user_id)


class CreateWorkspacePayload(BaseModel):
    name: str


@router.post("")
async def create_workspace(
    payload: CreateWorkspacePayload,
    authorization: str | None = Header(default=None),
    session: AsyncSession = Depends(get_session),
):
    user_id = get_user_id_from_token(authorization)
    repo = SqlAlchemyWorkspaceRepository(session)
    return await repo.create_workspace(user_id=user_id, name=payload.name)


@router.get("/{workspace_id}/idioms")
async def list_idioms(workspace_id: str, session: AsyncSession = Depends(get_session)):
    repo = SqlAlchemyWorkspaceRepository(session)
    return await repo.list_idioms(workspace_id=workspace_id)


class CreateIdiomPayload(BaseModel):
    text: str
    formality: str | None = None
    audio_url: str | None = None


@router.post("/{workspace_id}/idioms")
async def create_idiom(workspace_id: str, payload: CreateIdiomPayload, session: AsyncSession = Depends(get_session)):
    repo = SqlAlchemyWorkspaceRepository(session)
    return await repo.create_idiom(
        workspace_id=workspace_id, text=payload.text, formality=payload.formality, audio_url=payload.audio_url
    )


class UpdateIdiomPayload(BaseModel):
    text: str | None = None
    formality: str | None = None
    audio_url: str | None = None


@router.put("/idioms/{idiom_id}")
async def update_idiom(idiom_id: str, payload: UpdateIdiomPayload, session: AsyncSession = Depends(get_session)):
    repo = SqlAlchemyWorkspaceRepository(session)
    return await repo.update_idiom(idiom_id=idiom_id, data=payload.model_dump(exclude_none=True))


@router.delete("/idioms/{idiom_id}")
async def delete_idiom(idiom_id: str, session: AsyncSession = Depends(get_session)):
    repo = SqlAlchemyWorkspaceRepository(session)
    await repo.delete_idiom(idiom_id=idiom_id)
    return {"status": "deleted"}


@router.post("/idioms/{idiom_id}/archive")
async def archive_idiom(idiom_id: str, session: AsyncSession = Depends(get_session)):
    repo = SqlAlchemyWorkspaceRepository(session)
    await repo.archive_idiom(idiom_id=idiom_id)
    return {"status": "archived"}


# translations
@router.get("/idioms/{idiom_id}/translations")
async def list_translations(idiom_id: str, session: AsyncSession = Depends(get_session)):
    repo = SqlAlchemyWorkspaceRepository(session)
    return await repo.list_translations(idiom_id=idiom_id)


class AddTranslationPayload(BaseModel):
    language_code: str
    text: str


@router.post("/idioms/{idiom_id}/translations")
async def add_translation(idiom_id: str, payload: AddTranslationPayload, session: AsyncSession = Depends(get_session)):
    repo = SqlAlchemyWorkspaceRepository(session)
    return await repo.add_translation(idiom_id=idiom_id, language_code=payload.language_code, text=payload.text)


@router.delete("/translations/{translation_id}")
async def delete_translation(translation_id: str, session: AsyncSession = Depends(get_session)):
    repo = SqlAlchemyWorkspaceRepository(session)
    await repo.delete_translation(translation_id=translation_id)
    return {"status": "deleted"}


