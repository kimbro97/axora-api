from datetime import datetime
from uuid import UUID, uuid4

from sqlalchemy import DateTime, ForeignKey, String, Text, func
from sqlalchemy.dialects.postgresql import UUID as PG_UUID
from sqlalchemy.orm import Mapped, mapped_column

from src.main.domain.platform.issue_comment.issue_comment import IssueComment
from src.main.infras.db.base import Base


class IssueCommentModel(Base):
    __tablename__ = "issue_comments"

    id: Mapped[UUID] = mapped_column(PG_UUID(as_uuid=True), primary_key=True, default=uuid4)
    issue_id: Mapped[UUID] = mapped_column(
        PG_UUID(as_uuid=True), ForeignKey("issues.id"), nullable=False
    )
    author_type: Mapped[str] = mapped_column(String(50), nullable=False)
    author_id: Mapped[UUID | None] = mapped_column(PG_UUID(as_uuid=True), nullable=True)
    body: Mapped[str] = mapped_column(Text, nullable=False)
    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), server_default=func.now(), nullable=False
    )

    def to_domain(self) -> IssueComment:
        return IssueComment(
            id=self.id,
            issue_id=self.issue_id,
            author_type=self.author_type,
            author_id=self.author_id,
            body=self.body,
            created_at=self.created_at,
        )
