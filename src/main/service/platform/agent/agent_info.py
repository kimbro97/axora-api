from datetime import datetime
from uuid import UUID

from pydantic import BaseModel

from src.main.domain.platform.agent.agent import Agent, AgentStatus


class AgentInfo(BaseModel):
    id: UUID
    company_id: UUID
    name: str
    role: str
    title: str
    adapter_type: str
    status: AgentStatus
    budget_monthly_cents: int
    spent_monthly_cents: int
    reports_to: UUID | None
    paused_at: datetime | None
    pause_reason: str | None
    created_at: datetime | None
    updated_at: datetime | None

    @classmethod
    def from_domain(cls, agent: Agent) -> "AgentInfo":
        return cls(
            id=agent.id,
            company_id=agent.company_id,
            name=agent.name,
            role=agent.role,
            title=agent.title,
            adapter_type=agent.adapter_type,
            status=agent.status,
            budget_monthly_cents=agent.budget_monthly_cents,
            spent_monthly_cents=agent.spent_monthly_cents,
            reports_to=agent.reports_to,
            paused_at=agent.paused_at,
            pause_reason=agent.pause_reason,
            created_at=agent.created_at,
            updated_at=agent.updated_at,
        )
