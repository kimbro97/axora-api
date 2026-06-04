from uuid import UUID

from fastapi import APIRouter, Depends
from pydantic import BaseModel

from src.main.service.platform.project.project_command import CreateProjectCommand
from src.main.service.platform.project.project_service import ProjectService
from src.main.support.api_response import ApiResponse
from src.main.support.di import get_project_service

router = APIRouter(prefix="/companies/{company_id}/projects", tags=["projects"])


class CreateProjectRequest(BaseModel):
    name: str
    slug: str


@router.post("")
async def create_project(
    company_id: UUID,
    body: CreateProjectRequest,
    service: ProjectService = Depends(get_project_service),
) -> ApiResponse:
    info = await service.create(CreateProjectCommand(
        company_id=company_id, name=body.name, slug=body.slug
    ))
    return ApiResponse.created(info)


@router.get("")
async def list_projects(
    company_id: UUID,
    service: ProjectService = Depends(get_project_service),
) -> ApiResponse:
    return ApiResponse.ok(await service.list_by_company(company_id))
