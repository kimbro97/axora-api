from typing import Protocol
from uuid import UUID

from src.main.domain.platform.issue_comment.issue_comment import IssueComment


class IssueCommentRepository(Protocol):
    async def find_by_issue_id(self, issue_id: UUID) -> list[IssueComment]: ...
    async def save(self, comment: IssueComment) -> IssueComment: ...
