from uuid import UUID

import structlog
from sqlalchemy.ext.asyncio import AsyncSession

from src.main.adapter.mock_adapter import MockAdapter
from src.main.facade.heartbeat_facade import HeartbeatFacade
from src.main.infras.db.database import engine
from src.main.infras.db.platform.agent.agent_repository import SqlAlchemyAgentRepository
from src.main.infras.db.platform.goal.goal_repository import SqlAlchemyGoalRepository
from src.main.infras.db.platform.heartbeat.activity_log_repository import SqlAlchemyActivityLogRepository
from src.main.infras.db.platform.heartbeat.heartbeat_run_repository import SqlAlchemyHeartbeatRunRepository
from src.main.infras.db.platform.issue.issue_repository import SqlAlchemyIssueRepository
from src.main.service.platform.agent.agent_service import AgentService
from src.main.service.platform.heartbeat.activity_log_service import ActivityLogService
from src.main.service.platform.heartbeat.heartbeat_run_service import HeartbeatRunService
from src.main.service.platform.issue.issue_service import IssueService
from src.main.support.config import settings

log = structlog.get_logger()


async def run_heartbeat(ctx: dict, agent_id: str, company_id: str) -> None:
    log.info("heartbeat.started", agent_id=agent_id)
    async with AsyncSession(engine) as session:
        async with session.begin():
            facade = HeartbeatFacade(
                agent_service=AgentService(SqlAlchemyAgentRepository(session)),
                issue_service=IssueService(SqlAlchemyIssueRepository(session), SqlAlchemyGoalRepository(session)),
                run_service=HeartbeatRunService(SqlAlchemyHeartbeatRunRepository(session)),
                activity_log_service=ActivityLogService(SqlAlchemyActivityLogRepository(session)),
                adapter=MockAdapter(),
            )
            run_info = await facade.run(
                agent_id=UUID(agent_id),
                company_id=UUID(company_id),
            )
    log.info("heartbeat.finished", agent_id=agent_id, run_id=str(run_info.id), status=run_info.status)


class WorkerSettings:
    functions = [run_heartbeat]
    redis_settings = {"host": settings.REDIS_HOST, "port": settings.REDIS_PORT}
    max_jobs = 10
