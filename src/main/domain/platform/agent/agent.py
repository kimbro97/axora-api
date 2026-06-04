from dataclasses import dataclass, field
from datetime import datetime
from typing import Literal
from uuid import UUID, uuid4

AgentStatus = Literal["active", "paused", "inactive"]


@dataclass
class Agent:
    id: UUID
    company_id: UUID
    name: str
    role: str
    title: str
    adapter_type: str
    status: AgentStatus
    budget_monthly_cents: int
    spent_monthly_cents: int
    reports_to: UUID | None = None
    adapter_config: dict = field(default_factory=dict)
    paused_at: datetime | None = None
    pause_reason: str | None = None
    created_at: datetime | None = None
    updated_at: datetime | None = None

    @staticmethod
    def register(
        company_id: UUID,
        name: str,
        role: str,
        title: str,
        adapter_type: str,
        budget_monthly_cents: int = 0,
        reports_to: UUID | None = None,
        adapter_config: dict | None = None,
    ) -> "Agent":
        return Agent(
            id=uuid4(),
            company_id=company_id,
            name=name,
            role=role,
            title=title,
            adapter_type=adapter_type,
            status="active",
            budget_monthly_cents=budget_monthly_cents,
            spent_monthly_cents=0,
            reports_to=reports_to,
            adapter_config=adapter_config or {},
        )

    def is_paused(self) -> bool:
        return self.status == "paused"

    def over_budget(self) -> bool:
        if self.budget_monthly_cents <= 0:
            return False
        return self.spent_monthly_cents >= self.budget_monthly_cents
