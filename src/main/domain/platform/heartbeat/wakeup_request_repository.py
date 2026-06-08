from typing import Protocol
from uuid import UUID

from src.main.domain.platform.heartbeat.wakeup_request import WakeupRequest


class WakeupRequestRepository(Protocol):
    async def save(self, request: WakeupRequest) -> WakeupRequest: ...
