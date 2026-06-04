from datetime import datetime
from uuid import UUID

from pydantic import BaseModel

from src.main.domain.platform.company.company import Company


class CompanyInfo(BaseModel):
    id: UUID
    name: str
    slug: str
    created_at: datetime | None
    updated_at: datetime | None

    @classmethod
    def from_domain(cls, company: Company) -> "CompanyInfo":
        return cls(
            id=company.id,
            name=company.name,
            slug=company.slug,
            created_at=company.created_at,
            updated_at=company.updated_at,
        )
