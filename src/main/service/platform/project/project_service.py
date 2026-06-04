from uuid import UUID

from src.main.domain.platform.project.project import Project
from src.main.domain.platform.project.project_repository import ProjectRepository
from src.main.service.platform.project.project_command import CreateProjectCommand
from src.main.service.platform.project.project_info import ProjectInfo
from src.main.support.exception.platform_error import PlatformError


class ProjectService:
    def __init__(self, repo: ProjectRepository) -> None:
        self.project_repository: ProjectRepository = repo

    async def create(self, command: CreateProjectCommand) -> ProjectInfo:
        project = await self.project_repository.save(
            Project.create(command.company_id, command.name, command.slug)
        )
        return ProjectInfo.from_domain(project)

    async def get_by_id(self, company_id: UUID, project_id: UUID) -> ProjectInfo:
        project = await self.project_repository.find_by_id(project_id)
        if not project or project.company_id != company_id:
            raise PlatformError.PROJECT_NOT_FOUND.exception()
        return ProjectInfo.from_domain(project)

    async def list_by_company(self, company_id: UUID) -> list[ProjectInfo]:
        projects = await self.project_repository.find_by_company_id(company_id)
        return [ProjectInfo.from_domain(project) for project in projects]
