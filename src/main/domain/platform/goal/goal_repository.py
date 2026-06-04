from typing import Protocol
from uuid import UUID

from src.main.domain.platform.goal.goal import Goal, GoalStatus


class GoalRepository(Protocol):
    async def find_by_id(self, id: UUID) -> Goal | None: ...
    async def find_by_company_id(
        self,
        company_id: UUID,
        status: GoalStatus | None = None,
    ) -> list[Goal]: ...
    async def save(self, goal: Goal) -> Goal: ...
