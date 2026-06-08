from datetime import UTC, datetime
from uuid import UUID, uuid4

from sqlalchemy import DateTime, ForeignKey, Integer, String, Text
from sqlalchemy.dialects.postgresql import UUID as PG_UUID
from sqlalchemy.orm import Mapped, mapped_column

from src.main.domain.platform.heartbeat.heartbeat_run import HeartbeatRun
from src.main.infras.db.base import Base


class HeartbeatRunModel(Base):
    __tablename__ = "heartbeat_runs"

    id: Mapped[UUID] = mapped_column(PG_UUID(as_uuid=True), primary_key=True, default=uuid4)
    agent_id: Mapped[UUID] = mapped_column(PG_UUID(as_uuid=True), ForeignKey("agents.id"), nullable=False)
    issue_id: Mapped[UUID | None] = mapped_column(PG_UUID(as_uuid=True), ForeignKey("issues.id"), nullable=True)
    status: Mapped[str] = mapped_column(String(20), nullable=False, default="pending")
    output: Mapped[str | None] = mapped_column(String(50), nullable=True)
    total_cost_cents: Mapped[int] = mapped_column(Integer, nullable=False, default=0)
    error: Mapped[str | None] = mapped_column(Text, nullable=True)
    started_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), default=lambda: datetime.now(UTC))
    completed_at: Mapped[datetime | None] = mapped_column(DateTime(timezone=True), nullable=True)

    def to_domain(self) -> HeartbeatRun:
        return HeartbeatRun(
            id=self.id,
            agent_id=self.agent_id,
            issue_id=self.issue_id,
            status=self.status,
            output=self.output,
            total_cost_cents=self.total_cost_cents,
            error=self.error,
            started_at=self.started_at,
            completed_at=self.completed_at,
        )
