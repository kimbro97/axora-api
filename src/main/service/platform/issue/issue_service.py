from uuid import UUID

from src.main.domain.platform.goal.goal_repository import GoalRepository
from src.main.domain.platform.issue.issue import Issue, IssueStatus
from src.main.domain.platform.issue.issue_repository import IssueRepository
from src.main.service.platform.issue.issue_command import CreateIssueCommand, UpdateIssueCommand
from src.main.service.platform.issue.issue_info import IssueInfo
from src.main.support.exception.platform_error import PlatformError


class IssueService:
    def __init__(self, repo: IssueRepository, goal_repo: GoalRepository) -> None:
        self.issue_repository: IssueRepository = repo
        self.goal_repository: GoalRepository = goal_repo

    async def checkout(self, agent_id: UUID, run_id: UUID) -> IssueInfo | None:
        issue = await self.issue_repository.checkout_issue(agent_id, run_id)
        return IssueInfo.from_domain(issue) if issue else None

    async def create(self, command: CreateIssueCommand) -> IssueInfo:
        goal = await self.goal_repository.find_by_id(command.goal_id)
        if not goal or goal.company_id != command.company_id:
            raise PlatformError.GOAL_NOT_FOUND.exception()
        issue = await self.issue_repository.save(Issue.create(
            company_id=command.company_id,
            project_id=command.project_id,
            goal_id=command.goal_id,
            title=command.title,
            description=command.description,
            priority=command.priority,
            work_mode=command.work_mode,
            assignee_agent_id=command.assignee_agent_id,
            parent_id=command.parent_id,
            created_by_user_id=command.created_by_user_id,
        ))
        return IssueInfo.from_domain(issue)

    async def get_by_id(self, company_id: UUID, issue_id: UUID) -> IssueInfo:
        issue = await self.issue_repository.find_by_id(issue_id)
        if not issue or issue.company_id != company_id:
            raise PlatformError.ISSUE_NOT_FOUND.exception()
        return IssueInfo.from_domain(issue)

    async def list_by_company(
        self,
        company_id: UUID,
        status: IssueStatus | None = None,
        assignee_agent_id: UUID | None = None,
        goal_id: UUID | None = None,
    ) -> list[IssueInfo]:
        issues = await self.issue_repository.find_by_company_id(
            company_id,
            status=status,
            assignee_agent_id=assignee_agent_id,
            goal_id=goal_id,
        )
        return [IssueInfo.from_domain(issue) for issue in issues]

    async def update(self, command: UpdateIssueCommand) -> IssueInfo:
        issue = await self.issue_repository.find_by_id(command.issue_id)
        if not issue or issue.company_id != command.company_id:
            raise PlatformError.ISSUE_NOT_FOUND.exception()
        if command.title is not None:
            issue.title = command.title
        if command.description is not None:
            issue.description = command.description
        if command.priority is not None:
            issue.priority = command.priority
        if command.assignee_agent_id is not None:
            issue.assignee_agent_id = command.assignee_agent_id
        if command.status is not None:
            try:
                issue.transition_to(command.status)
            except ValueError:
                raise PlatformError.ISSUE_INVALID_TRANSITION.exception()
        issue = await self.issue_repository.save(issue)
        return IssueInfo.from_domain(issue)
