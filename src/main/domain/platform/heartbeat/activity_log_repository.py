from typing import Protocol

from src.main.domain.platform.heartbeat.activity_log import ActivityLog


class ActivityLogRepository(Protocol):
    async def save(self, log: ActivityLog) -> ActivityLog: ...
