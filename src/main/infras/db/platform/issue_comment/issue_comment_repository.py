from uuid import UUID

from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from src.main.domain.platform.issue_comment.issue_comment import IssueComment
from src.main.infras.db.platform.issue_comment.issue_comment_model import IssueCommentModel


class SqlAlchemyIssueCommentRepository:
    def __init__(self, session: AsyncSession) -> None:
        self._session = session

    async def find_by_issue_id(self, issue_id: UUID) -> list[IssueComment]:
        result = await self._session.execute(
            select(IssueCommentModel)
            .where(IssueCommentModel.issue_id == issue_id)
            .order_by(IssueCommentModel.created_at.asc())
        )
        return [row.to_domain() for row in result.scalars().all()]

    async def save(self, comment: IssueComment) -> IssueComment:
        row = await self._session.get(IssueCommentModel, comment.id)
        if row is None:
            row = IssueCommentModel(
                id=comment.id,
                issue_id=comment.issue_id,
                author_type=comment.author_type,
                author_id=comment.author_id,
                body=comment.body,
            )
            self._session.add(row)
        await self._session.flush()
        return row.to_domain()
