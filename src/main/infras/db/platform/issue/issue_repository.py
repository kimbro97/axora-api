from datetime import UTC, datetime
from uuid import UUID

from sqlalchemy import or_, select
from sqlalchemy.ext.asyncio import AsyncSession

from src.main.domain.platform.issue.issue import Issue, IssueStatus
from src.main.infras.db.platform.issue.issue_model import IssueModel


class SqlAlchemyIssueRepository:
    def __init__(self, session: AsyncSession) -> None:
        self._session = session

    async def find_by_id(self, id: UUID) -> Issue | None:
        row = await self._session.get(IssueModel, id)
        return row.to_domain() if row else None

    async def find_by_company_id(
        self,
        company_id: UUID,
        status: IssueStatus | None = None,
        assignee_agent_id: UUID | None = None,
        goal_id: UUID | None = None,
    ) -> list[Issue]:
        stmt = select(IssueModel).where(IssueModel.company_id == company_id)
        if status is not None:
            stmt = stmt.where(IssueModel.status == status)
        if assignee_agent_id is not None:
            stmt = stmt.where(IssueModel.assignee_agent_id == assignee_agent_id)
        if goal_id is not None:
            stmt = stmt.where(IssueModel.goal_id == goal_id)
        result = await self._session.execute(stmt)
        return [row.to_domain() for row in result.scalars().all()]

    async def save(self, issue: Issue) -> Issue:
        row = await self._session.get(IssueModel, issue.id)
        if row is None:
            row = IssueModel(
                id=issue.id,
                company_id=issue.company_id,
                project_id=issue.project_id,
                goal_id=issue.goal_id,
                parent_id=issue.parent_id,
                title=issue.title,
                description=issue.description,
                status=issue.status,
                priority=issue.priority,
                work_mode=issue.work_mode,
                assignee_agent_id=issue.assignee_agent_id,
                checkout_run_id=issue.checkout_run_id,
                execution_run_id=issue.execution_run_id,
                execution_locked_at=issue.execution_locked_at,
                execution_state=issue.execution_state,
                created_by_agent_id=issue.created_by_agent_id,
                created_by_user_id=issue.created_by_user_id,
            )
            self._session.add(row)
        else:
            row.title = issue.title
            row.description = issue.description
            row.status = issue.status
            row.priority = issue.priority
            row.work_mode = issue.work_mode
            row.assignee_agent_id = issue.assignee_agent_id
            row.checkout_run_id = issue.checkout_run_id
            row.execution_run_id = issue.execution_run_id
            row.execution_locked_at = issue.execution_locked_at
            row.execution_state = issue.execution_state
        await self._session.flush()
        return row.to_domain()

    async def checkout_issue(self, agent_id: UUID, run_id: UUID) -> Issue | None:
        """
        backlog/todo 상태 이슈를 SELECT FOR UPDATE SKIP LOCKED으로 원자적으로 점유.
        동시 호출 시 한 워커만 성공, 나머지는 None 반환.
        """
        stmt = (
            select(IssueModel)
            .where(
                IssueModel.status.in_(["backlog", "todo"]),
                or_(
                    IssueModel.assignee_agent_id == agent_id,
                    IssueModel.assignee_agent_id.is_(None),
                ),
                IssueModel.checkout_run_id.is_(None),
            )
            .order_by(IssueModel.priority.desc(), IssueModel.created_at.asc())
            .limit(1)
            .with_for_update(skip_locked=True)
        )
        result = await self._session.execute(stmt)
        row = result.scalar_one_or_none()
        if row is None:
            return None

        row.status = "in_progress"
        row.checkout_run_id = run_id
        row.execution_run_id = run_id
        row.execution_locked_at = datetime.now(UTC)
        row.assignee_agent_id = agent_id
        await self._session.flush()
        return row.to_domain()
