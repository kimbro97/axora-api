from arq import ArqRedis, create_pool
from arq.connections import RedisSettings
from fastapi import Depends
from sqlalchemy.ext.asyncio import AsyncSession

from src.main.infras.db.database import get_db
from src.main.support.config import settings

_arq_pool: ArqRedis | None = None


async def get_arq() -> ArqRedis:
    global _arq_pool
    if _arq_pool is None:
        _arq_pool = await create_pool(RedisSettings(host=settings.REDIS_HOST, port=settings.REDIS_PORT))
    return _arq_pool
from src.main.infras.db.platform.agent.agent_repository import SqlAlchemyAgentRepository
from src.main.infras.db.platform.company.company_repository import SqlAlchemyCompanyRepository
from src.main.infras.db.platform.goal.goal_repository import SqlAlchemyGoalRepository
from src.main.infras.db.platform.issue.issue_repository import SqlAlchemyIssueRepository
from src.main.infras.db.platform.project.project_repository import SqlAlchemyProjectRepository
from src.main.service.platform.agent.agent_service import AgentService
from src.main.service.platform.company.company_service import CompanyService
from src.main.service.platform.goal.goal_service import GoalService
from src.main.service.platform.issue.issue_service import IssueService
from src.main.service.platform.project.project_service import ProjectService


def get_company_service(session: AsyncSession = Depends(get_db)) -> CompanyService:
    return CompanyService(SqlAlchemyCompanyRepository(session))


def get_agent_service(session: AsyncSession = Depends(get_db)) -> AgentService:
    return AgentService(SqlAlchemyAgentRepository(session))


def get_project_service(session: AsyncSession = Depends(get_db)) -> ProjectService:
    return ProjectService(SqlAlchemyProjectRepository(session))


def get_goal_service(session: AsyncSession = Depends(get_db)) -> GoalService:
    return GoalService(SqlAlchemyGoalRepository(session))


def get_issue_service(session: AsyncSession = Depends(get_db)) -> IssueService:
    return IssueService(
        SqlAlchemyIssueRepository(session),
        SqlAlchemyGoalRepository(session),
    )
