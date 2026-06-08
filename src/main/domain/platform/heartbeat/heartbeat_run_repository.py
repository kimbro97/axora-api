from typing import Protocol
from uuid import UUID

from src.main.domain.platform.heartbeat.heartbeat_run import HeartbeatRun


class HeartbeatRunRepository(Protocol):
    async def save(self, run: HeartbeatRun) -> HeartbeatRun: ...
    async def find_by_id(self, run_id: UUID) -> HeartbeatRun | None: ...
    async def find_by_agent_id(self, agent_id: UUID, limit: int = 20) -> list[HeartbeatRun]: ...
