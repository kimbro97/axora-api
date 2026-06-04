from uuid import UUID

from fastapi import APIRouter, Depends
from pydantic import BaseModel

from src.main.domain.platform.issue.issue import IssuePriority, IssueStatus
from src.main.service.platform.issue.issue_command import CreateIssueCommand, UpdateIssueCommand
from src.main.service.platform.issue.issue_service import IssueService
from src.main.support.api_response import ApiResponse
from src.main.support.di import get_issue_service

router = APIRouter(prefix="/companies/{company_id}/issues", tags=["issues"])


class CreateIssueRequest(BaseModel):
    project_id: UUID
    goal_id: UUID
    title: str
    description: str | None = None
    priority: IssuePriority = "medium"
    assignee_agent_id: UUID | None = None
    parent_id: UUID | None = None
    work_mode: str = "auto"


class UpdateIssueRequest(BaseModel):
    title: str | None = None
    description: str | None = None
    status: IssueStatus | None = None
    priority: IssuePriority | None = None
    assignee_agent_id: UUID | None = None


@router.post("")
async def create_issue(
    company_id: UUID,
    body: CreateIssueRequest,
    service: IssueService = Depends(get_issue_service),
) -> ApiResponse:
    command = CreateIssueCommand(
        company_id=company_id,
        project_id=body.project_id,
        goal_id=body.goal_id,
        title=body.title,
        description=body.description,
        priority=body.priority,
        assignee_agent_id=body.assignee_agent_id,
        parent_id=body.parent_id,
        work_mode=body.work_mode,
    )
    info = await service.create(command)
    return ApiResponse.created(info)


@router.get("")
async def list_issues(
    company_id: UUID,
    status: IssueStatus | None = None,
    assignee_agent_id: UUID | None = None,
    goal_id: UUID | None = None,
    service: IssueService = Depends(get_issue_service),
) -> ApiResponse:
    info_list = await service.list_by_company(
        company_id,
        status=status,
        assignee_agent_id=assignee_agent_id,
        goal_id=goal_id,
    )
    return ApiResponse.ok(info_list)


@router.patch("/{issue_id}")
async def update_issue(
    company_id: UUID,
    issue_id: UUID,
    body: UpdateIssueRequest,
    service: IssueService = Depends(get_issue_service),
) -> ApiResponse:
    command = UpdateIssueCommand(
        company_id=company_id,
        issue_id=issue_id,
        title=body.title,
        description=body.description,
        status=body.status,
        priority=body.priority,
        assignee_agent_id=body.assignee_agent_id,
    )
    info = await service.update(command)
    return ApiResponse.ok(info)
