from datetime import datetime
from uuid import UUID

from pydantic import BaseModel

from src.main.domain.platform.project.project import Project, ProjectStatus


class ProjectInfo(BaseModel):
    id: UUID
    company_id: UUID
    name: str
    slug: str
    status: ProjectStatus
    created_at: datetime | None
    updated_at: datetime | None

    @classmethod
    def from_domain(cls, project: Project) -> "ProjectInfo":
        return cls(
            id=project.id,
            company_id=project.company_id,
            name=project.name,
            slug=project.slug,
            status=project.status,
            created_at=project.created_at,
            updated_at=project.updated_at,
        )
