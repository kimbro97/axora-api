from uuid import UUID

from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from src.main.domain.platform.company.company import Company
from src.main.infras.db.platform.company.company_model import CompanyModel


class SqlAlchemyCompanyRepository:
    def __init__(self, session: AsyncSession) -> None:
        self._session = session

    async def find_by_id(self, id: UUID) -> Company | None:
        row = await self._session.get(CompanyModel, id)
        return row.to_domain() if row else None

    async def find_by_slug(self, slug: str) -> Company | None:
        result = await self._session.execute(
            select(CompanyModel).where(CompanyModel.slug == slug)
        )
        row = result.scalar_one_or_none()
        return row.to_domain() if row else None

    async def save(self, company: Company) -> Company:
        row = await self._session.get(CompanyModel, company.id)
        if row is None:
            row = CompanyModel(id=company.id, name=company.name, slug=company.slug)
            self._session.add(row)
        else:
            row.name = company.name
            row.slug = company.slug
        await self._session.flush()
        return row.to_domain()
