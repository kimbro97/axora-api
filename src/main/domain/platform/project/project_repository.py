from typing import Protocol
from uuid import UUID

from src.main.domain.platform.project.project import Project


class ProjectRepository(Protocol):
    async def find_by_id(self, id: UUID) -> Project | None: ...
    async def find_by_company_id(self, company_id: UUID) -> list[Project]: ...
    async def save(self, project: Project) -> Project: ...
