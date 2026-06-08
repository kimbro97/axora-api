from uuid import UUID

from arq import ArqRedis
from fastapi import APIRouter, Depends
from pydantic import BaseModel

from src.main.domain.platform.agent.agent import AgentStatus
from src.main.domain.platform.heartbeat.wakeup_request import WakeupRequest
from src.main.infras.db.platform.heartbeat.wakeup_request_repository import SqlAlchemyWakeupRequestRepository
from src.main.service.platform.agent.agent_command import RegisterAgentCommand, UpdateAgentCommand
from src.main.service.platform.agent.agent_service import AgentService
from src.main.support.api_response import ApiResponse
from src.main.support.di import get_agent_service, get_arq, get_db
from sqlalchemy.ext.asyncio import AsyncSession

router = APIRouter(prefix="/companies/{company_id}/agents", tags=["agents"])


class RegisterAgentRequest(BaseModel):
    name: str
    role: str
    title: str
    adapter_type: str
    budget_monthly_cents: int = 0
    reports_to: UUID | None = None
    adapter_config: dict = {}


class UpdateAgentRequest(BaseModel):
    name: str | None = None
    status: AgentStatus | None = None
    budget_monthly_cents: int | None = None


@router.post("")
async def register_agent(
    company_id: UUID,
    body: RegisterAgentRequest,
    service: AgentService = Depends(get_agent_service),
) -> ApiResponse:
    command = RegisterAgentCommand(
        company_id=company_id,
        name=body.name,
        role=body.role,
        title=body.title,
        adapter_type=body.adapter_type,
        budget_monthly_cents=body.budget_monthly_cents,
        reports_to=body.reports_to,
        adapter_config=body.adapter_config,
    )
    info = await service.register(command)
    return ApiResponse.created(info)


@router.get("")
async def list_agents(
    company_id: UUID,
    service: AgentService = Depends(get_agent_service),
) -> ApiResponse:
    info_list = await service.list_by_company(company_id)
    return ApiResponse.ok(info_list)


@router.patch("/{agent_id}")
async def update_agent(
    company_id: UUID,
    agent_id: UUID,
    body: UpdateAgentRequest,
    service: AgentService = Depends(get_agent_service),
) -> ApiResponse:
    command = UpdateAgentCommand(
        company_id=company_id,
        agent_id=agent_id,
        name=body.name,
        status=body.status,
        budget_monthly_cents=body.budget_monthly_cents,
    )
    info = await service.update(command)
    return ApiResponse.ok(info)


@router.post("/{agent_id}/wakeup")
async def wakeup_agent(
    company_id: UUID,
    agent_id: UUID,
    session: AsyncSession = Depends(get_db),
    arq: ArqRedis = Depends(get_arq),
) -> ApiResponse:
    request = WakeupRequest.create(agent_id=agent_id, reason="manual")
    await SqlAlchemyWakeupRequestRepository(session).save(request)
    await arq.enqueue_job("run_heartbeat", str(agent_id), str(company_id))
    return ApiResponse.ok({"wakeup_request_id": str(request.id), "status": "queued"})
