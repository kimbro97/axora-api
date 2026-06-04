from fastapi import APIRouter, Depends

from pydantic import BaseModel

from src.main.service.platform.company.company_command import CreateCompanyCommand
from src.main.service.platform.company.company_service import CompanyService
from src.main.support.api_response import ApiResponse
from src.main.support.di import get_company_service

router = APIRouter(prefix="/companies", tags=["companies"])


class CreateCompanyRequest(BaseModel):
    name: str
    slug: str


@router.post("")
async def create_company(
    body: CreateCompanyRequest,
    service: CompanyService = Depends(get_company_service),
) -> ApiResponse:
    info = await service.create(CreateCompanyCommand(name=body.name, slug=body.slug))
    return ApiResponse.created(info)
