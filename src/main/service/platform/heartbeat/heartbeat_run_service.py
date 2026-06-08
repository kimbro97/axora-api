from uuid import UUID

from src.main.domain.platform.heartbeat.heartbeat_run import HeartbeatRun
from src.main.domain.platform.heartbeat.heartbeat_run_repository import HeartbeatRunRepository
from src.main.service.platform.heartbeat.heartbeat_run_info import HeartbeatRunInfo
from src.main.support.exception.platform_error import PlatformError


class HeartbeatRunService:
    def __init__(self, run_repository: HeartbeatRunRepository) -> None:
        self.run_repository = run_repository

    async def create(self, agent_id: UUID) -> HeartbeatRunInfo:
        run = await self.run_repository.save(HeartbeatRun.create(agent_id))
        return HeartbeatRunInfo.from_domain(run)

    async def start(self, run_id: UUID, issue_id: UUID) -> HeartbeatRunInfo:
        run = await self._get(run_id)
        run.start(issue_id)
        run = await self.run_repository.save(run)
        return HeartbeatRunInfo.from_domain(run)

    async def complete(self, run_id: UUID, output: str, cost_cents: int = 0) -> HeartbeatRunInfo:
        run = await self._get(run_id)
        run.complete(output, cost_cents)
        run = await self.run_repository.save(run)
        return HeartbeatRunInfo.from_domain(run)

    async def reject(self, run_id: UUID, reason: str) -> HeartbeatRunInfo:
        run = await self._get(run_id)
        run.reject(reason)
        run = await self.run_repository.save(run)
        return HeartbeatRunInfo.from_domain(run)

    async def fail(self, run_id: UUID, error: str) -> HeartbeatRunInfo:
        run = await self._get(run_id)
        run.fail(error)
        run = await self.run_repository.save(run)
        return HeartbeatRunInfo.from_domain(run)

    async def list_by_agent(self, agent_id: UUID, limit: int = 20) -> list[HeartbeatRunInfo]:
        runs = await self.run_repository.find_by_agent_id(agent_id, limit)
        return [HeartbeatRunInfo.from_domain(run) for run in runs]

    async def _get(self, run_id: UUID) -> HeartbeatRun:
        run = await self.run_repository.find_by_id(run_id)
        if not run:
            raise PlatformError.RUN_NOT_FOUND.exception()
        return run
