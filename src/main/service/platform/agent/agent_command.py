from dataclasses import dataclass, field
from uuid import UUID

from src.main.domain.platform.agent.agent import AgentStatus


@dataclass
class RegisterAgentCommand:
    company_id: UUID
    name: str
    role: str
    title: str
    adapter_type: str
    budget_monthly_cents: int = 0
    reports_to: UUID | None = None
    adapter_config: dict = field(default_factory=dict)


@dataclass
class UpdateAgentCommand:
    company_id: UUID
    agent_id: UUID
    name: str | None = None
    status: AgentStatus | None = None
    budget_monthly_cents: int | None = None


@dataclass
class PauseAgentCommand:
    company_id: UUID
    agent_id: UUID
    reason: str
