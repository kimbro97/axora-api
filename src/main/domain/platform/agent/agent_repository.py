from typing import Protocol
from uuid import UUID

from src.main.domain.platform.agent.agent import Agent


class AgentRepository(Protocol):
    async def find_by_id(self, id: UUID) -> Agent | None: ...
    async def find_by_company_id(self, company_id: UUID) -> list[Agent]: ...
    async def save(self, agent: Agent) -> Agent: ...
