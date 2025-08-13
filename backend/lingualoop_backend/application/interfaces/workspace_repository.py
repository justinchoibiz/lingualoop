from __future__ import annotations

from abc import ABC, abstractmethod
from typing import Sequence


class WorkspaceRepository(ABC):
    @abstractmethod
    async def list_workspaces(self, *, user_id: str) -> Sequence[dict]: ...

    @abstractmethod
    async def create_workspace(self, *, user_id: str, name: str) -> dict: ...

    @abstractmethod
    async def list_idioms(self, *, workspace_id: str) -> Sequence[dict]: ...

    @abstractmethod
    async def create_idiom(
        self,
        *,
        workspace_id: str,
        text: str,
        formality: str | None,
        audio_url: str | None,
    ) -> dict: ...

    @abstractmethod
    async def update_idiom(self, *, idiom_id: str, data: dict) -> dict: ...

    @abstractmethod
    async def delete_idiom(self, *, idiom_id: str) -> None: ...

    @abstractmethod
    async def archive_idiom(self, *, idiom_id: str) -> None: ...

    @abstractmethod
    async def list_translations(self, *, idiom_id: str) -> list[dict]: ...

    @abstractmethod
    async def add_translation(self, *, idiom_id: str, language_code: str, text: str) -> dict: ...

    @abstractmethod
    async def delete_translation(self, *, translation_id: str) -> None: ...


