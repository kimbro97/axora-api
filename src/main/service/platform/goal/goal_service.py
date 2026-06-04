from uuid import UUID

from src.main.domain.platform.goal.goal import Goal, GoalStatus
from src.main.domain.platform.goal.goal_repository import GoalRepository
from src.main.service.platform.goal.goal_command import CreateGoalCommand
from src.main.service.platform.goal.goal_info import GoalInfo
from src.main.support.exception.platform_error import PlatformError


class GoalService:
    def __init__(self, repo: GoalRepository) -> None:
        self.goal_repository: GoalRepository = repo

    async def create(self, command: CreateGoalCommand) -> GoalInfo:
        if command.parent_goal_id:
            parent = await self.goal_repository.find_by_id(command.parent_goal_id)
            if not parent or parent.company_id != command.company_id:
                raise PlatformError.GOAL_NOT_FOUND.exception()
        goal = await self.goal_repository.save(Goal.create(
            company_id=command.company_id,
            project_id=command.project_id,
            title=command.title,
            description=command.description,
            parent_goal_id=command.parent_goal_id,
        ))
        return GoalInfo.from_domain(goal)

    async def get_by_id(self, company_id: UUID, goal_id: UUID) -> GoalInfo:
        goal = await self.goal_repository.find_by_id(goal_id)
        if not goal or goal.company_id != company_id:
            raise PlatformError.GOAL_NOT_FOUND.exception()
        return GoalInfo.from_domain(goal)

    async def list_by_company(self, company_id: UUID, status: GoalStatus | None = None) -> list[GoalInfo]:
        goals = await self.goal_repository.find_by_company_id(company_id, status=status)
        return [GoalInfo.from_domain(goal) for goal in goals]
