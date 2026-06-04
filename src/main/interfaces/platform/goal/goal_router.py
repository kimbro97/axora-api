from uuid import UUID

from fastapi import APIRouter, Depends
from pydantic import BaseModel

from src.main.domain.platform.goal.goal import GoalStatus
from src.main.service.platform.goal.goal_command import CreateGoalCommand
from src.main.service.platform.goal.goal_service import GoalService
from src.main.support.api_response import ApiResponse
from src.main.support.di import get_goal_service

router = APIRouter(prefix="/companies/{company_id}/goals", tags=["goals"])


class CreateGoalRequest(BaseModel):
    project_id: UUID
    title: str
    description: str | None = None
    parent_goal_id: UUID | None = None


@router.post("")
async def create_goal(
    company_id: UUID,
    body: CreateGoalRequest,
    service: GoalService = Depends(get_goal_service),
) -> ApiResponse:
    info = await service.create(CreateGoalCommand(
        company_id=company_id,
        project_id=body.project_id,
        title=body.title,
        description=body.description,
        parent_goal_id=body.parent_goal_id,
    ))
    return ApiResponse.created(info)


@router.get("")
async def list_goals(
    company_id: UUID,
    status: GoalStatus | None = None,
    service: GoalService = Depends(get_goal_service),
) -> ApiResponse:
    return ApiResponse.ok(await service.list_by_company(company_id, status=status))
