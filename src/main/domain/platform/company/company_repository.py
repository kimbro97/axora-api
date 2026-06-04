from typing import Protocol
from uuid import UUID

from src.main.domain.platform.company.company import Company


class CompanyRepository(Protocol):
    async def find_by_id(self, id: UUID) -> Company | None: ...
    async def find_by_slug(self, slug: str) -> Company | None: ...
    async def save(self, company: Company) -> Company: ...
