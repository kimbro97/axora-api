from datetime import datetime
from uuid import UUID, uuid4

from sqlalchemy import DateTime, ForeignKey, Integer, String, Text
from sqlalchemy.dialects.postgresql import JSONB, UUID as PG_UUID
from sqlalchemy.orm import Mapped, mapped_column

from src.main.domain.platform.agent.agent import Agent
from src.main.infras.db.base import Base, TimestampMixin


class AgentModel(Base, TimestampMixin):
    __tablename__ = "agents"

    id: Mapped[UUID] = mapped_column(PG_UUID(as_uuid=True), primary_key=True, default=uuid4)
    company_id: Mapped[UUID] = mapped_column(
        PG_UUID(as_uuid=True), ForeignKey("companies.id"), nullable=False
    )
    name: Mapped[str] = mapped_column(String(200), nullable=False)
    role: Mapped[str] = mapped_column(String(100), nullable=False)
    title: Mapped[str] = mapped_column(String(200), nullable=False)
    reports_to: Mapped[UUID | None] = mapped_column(
        PG_UUID(as_uuid=True), ForeignKey("agents.id"), nullable=True
    )
    adapter_type: Mapped[str] = mapped_column(String(100), nullable=False)
    adapter_config: Mapped[dict] = mapped_column(JSONB, nullable=False, default=dict)
    status: Mapped[str] = mapped_column(String(50), nullable=False, default="active")
    budget_monthly_cents: Mapped[int] = mapped_column(Integer, nullable=False, default=0)
    spent_monthly_cents: Mapped[int] = mapped_column(Integer, nullable=False, default=0)
    paused_at: Mapped[datetime | None] = mapped_column(DateTime(timezone=True), nullable=True)
    pause_reason: Mapped[str | None] = mapped_column(Text, nullable=True)

    def to_domain(self) -> Agent:
        return Agent(
            id=self.id,
            company_id=self.company_id,
            name=self.name,
            role=self.role,
            title=self.title,
            reports_to=self.reports_to,
            adapter_type=self.adapter_type,
            adapter_config=self.adapter_config or {},
            status=self.status,
            budget_monthly_cents=self.budget_monthly_cents,
            spent_monthly_cents=self.spent_monthly_cents,
            paused_at=self.paused_at,
            pause_reason=self.pause_reason,
            created_at=self.created_at,
            updated_at=self.updated_at,
        )
