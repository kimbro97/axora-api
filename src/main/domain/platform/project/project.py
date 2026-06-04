from dataclasses import dataclass
from datetime import datetime
from typing import Literal
from uuid import UUID, uuid4

ProjectStatus = Literal["active", "archived"]


@dataclass
class Project:
    id: UUID
    company_id: UUID
    name: str
    slug: str
    status: ProjectStatus
    created_at: datetime | None = None
    updated_at: datetime | None = None

    @staticmethod
    def create(company_id: UUID, name: str, slug: str) -> "Project":
        return Project(id=uuid4(), company_id=company_id, name=name, slug=slug, status="active")
