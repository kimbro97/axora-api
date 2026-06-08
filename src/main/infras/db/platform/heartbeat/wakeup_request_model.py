from datetime import UTC, datetime
from uuid import UUID, uuid4

from sqlalchemy import DateTime, ForeignKey, String
from sqlalchemy.dialects.postgresql import UUID as PG_UUID
from sqlalchemy.orm import Mapped, mapped_column

from src.main.domain.platform.heartbeat.wakeup_request import WakeupRequest
from src.main.infras.db.base import Base


class WakeupRequestModel(Base):
    __tablename__ = "agent_wakeup_requests"

    id: Mapped[UUID] = mapped_column(PG_UUID(as_uuid=True), primary_key=True, default=uuid4)
    agent_id: Mapped[UUID] = mapped_column(PG_UUID(as_uuid=True), ForeignKey("agents.id"), nullable=False)
    reason: Mapped[str] = mapped_column(String(50), nullable=False)
    status: Mapped[str] = mapped_column(String(20), nullable=False, default="queued")
    scheduled_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), default=lambda: datetime.now(UTC))
    picked_up_at: Mapped[datetime | None] = mapped_column(DateTime(timezone=True), nullable=True)
    run_id: Mapped[UUID | None] = mapped_column(PG_UUID(as_uuid=True), ForeignKey("heartbeat_runs.id"), nullable=True)

    def to_domain(self) -> WakeupRequest:
        return WakeupRequest(
            id=self.id,
            agent_id=self.agent_id,
            reason=self.reason,
            status=self.status,
            scheduled_at=self.scheduled_at,
            picked_up_at=self.picked_up_at,
            run_id=self.run_id,
        )
