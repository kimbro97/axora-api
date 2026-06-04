from typing import Protocol
from uuid import UUID

from src.main.domain.platform.issue.issue import Issue, IssueStatus


class IssueRepository(Protocol):
    async def find_by_id(self, id: UUID) -> Issue | None: ...
    async def find_by_company_id(
        self,
        company_id: UUID,
        status: IssueStatus | None = None,
        assignee_agent_id: UUID | None = None,
        goal_id: UUID | None = None,
    ) -> list[Issue]: ...
    async def save(self, issue: Issue) -> Issue: ...
    async def checkout_issue(self, agent_id: UUID, run_id: UUID) -> Issue | None:
        """
        backlog/todo 상태 이슈를 SELECT FOR UPDATE SKIP LOCKED으로 원자적으로 점유.
        동시 호출 시 한 워커만 성공, 나머지는 None 반환.
        """
        ...
