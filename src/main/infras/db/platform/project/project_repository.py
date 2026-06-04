from uuid import UUID

from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from src.main.domain.platform.project.project import Project
from src.main.infras.db.platform.project.project_model import ProjectModel


class SqlAlchemyProjectRepository:
    def __init__(self, session: AsyncSession) -> None:
        self._session = session

    async def find_by_id(self, id: UUID) -> Project | None:
        row = await self._session.get(ProjectModel, id)
        return row.to_domain() if row else None

    async def find_by_company_id(self, company_id: UUID) -> list[Project]:
        result = await self._session.execute(
            select(ProjectModel).where(ProjectModel.company_id == company_id)
        )
        return [row.to_domain() for row in result.scalars().all()]

    async def save(self, project: Project) -> Project:
        row = await self._session.get(ProjectModel, project.id)
        if row is None:
            row = ProjectModel(
                id=project.id,
                company_id=project.company_id,
                name=project.name,
                slug=project.slug,
                status=project.status,
            )
            self._session.add(row)
        else:
            row.name = project.name
            row.slug = project.slug
            row.status = project.status
        await self._session.flush()
        return row.to_domain()
