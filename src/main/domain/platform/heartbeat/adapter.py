from dataclasses import dataclass
from typing import Literal, Protocol
from uuid import UUID

AdapterOutcome = Literal["completed", "needs_approval", "failed"]


@dataclass
class AdapterContext:
    """어댑터가 실행에 필요한 최소 정보 (할 일 brief)."""
    run_id: UUID
    issue_id: UUID
    issue_title: str
    issue_description: str | None = None


@dataclass
class AdapterResult:
    outcome: AdapterOutcome
    cost_cents: int = 0
    notes: str | None = None
    error: str | None = None


class Adapter(Protocol):
    async def execute(self, context: AdapterContext) -> AdapterResult: ...
