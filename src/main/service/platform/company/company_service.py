from uuid import UUID

from src.main.domain.platform.company.company import Company
from src.main.domain.platform.company.company_repository import CompanyRepository
from src.main.service.platform.company.company_command import CreateCompanyCommand
from src.main.service.platform.company.company_info import CompanyInfo
from src.main.support.exception.platform_error import PlatformError


class CompanyService:
    def __init__(self, repo: CompanyRepository) -> None:
        self.company_repository: CompanyRepository = repo

    async def create(self, command: CreateCompanyCommand) -> CompanyInfo:
        if await self.company_repository.find_by_slug(command.slug):
            raise PlatformError.COMPANY_SLUG_DUPLICATE.exception()
        company = await self.company_repository.save(Company.create(command.name, command.slug))
        return CompanyInfo.from_domain(company)

    async def get_by_id(self, id: UUID) -> CompanyInfo:
        company = await self.company_repository.find_by_id(id)
        if not company:
            raise PlatformError.COMPANY_NOT_FOUND.exception()
        return CompanyInfo.from_domain(company)
