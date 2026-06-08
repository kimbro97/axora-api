from datetime import UTC, datetime
from uuid import UUID

from src.main.domain.platform.agent.agent import Agent
from src.main.domain.platform.agent.agent_repository import AgentRepository
from src.main.service.platform.agent.agent_command import (
    PauseAgentCommand,
    RegisterAgentCommand,
    UpdateAgentCommand,
)
from src.main.service.platform.agent.agent_info import AgentInfo
from src.main.support.exception.platform_error import PlatformError


class AgentService:
    def __init__(self, repo: AgentRepository) -> None:
        self.agent_repository: AgentRepository = repo

    async def register(self, command: RegisterAgentCommand) -> AgentInfo:
        agent = await self.agent_repository.save(Agent.register(
            company_id=command.company_id,
            name=command.name,
            role=command.role,
            title=command.title,
            adapter_type=command.adapter_type,
            budget_monthly_cents=command.budget_monthly_cents,
            reports_to=command.reports_to,
            adapter_config=command.adapter_config,
        ))
        return AgentInfo.from_domain(agent)

    async def get_by_id(self, company_id: UUID, agent_id: UUID) -> AgentInfo:
        agent = await self.agent_repository.find_by_id(agent_id)
        if not agent or agent.company_id != company_id:
            raise PlatformError.AGENT_NOT_FOUND.exception()
        return AgentInfo.from_domain(agent)

    async def list_by_company(self, company_id: UUID) -> list[AgentInfo]:
        agents = await self.agent_repository.find_by_company_id(company_id)
        return [AgentInfo.from_domain(agent) for agent in agents]

    async def update(self, command: UpdateAgentCommand) -> AgentInfo:
        agent = await self.agent_repository.find_by_id(command.agent_id)
        if not agent or agent.company_id != command.company_id:
            raise PlatformError.AGENT_NOT_FOUND.exception()
        if command.name is not None:
            agent.name = command.name
        if command.status is not None:
            agent.status = command.status
        if command.budget_monthly_cents is not None:
            agent.budget_monthly_cents = command.budget_monthly_cents
        agent = await self.agent_repository.save(agent)
        return AgentInfo.from_domain(agent)

    async def enforce_budget(self, agent_id: UUID) -> bool:
        """예산 초과 시 에이전트를 paused 처리하고 True 반환. 정상이면 False."""
        agent = await self.agent_repository.find_by_id(agent_id)
        if not agent or not agent.over_budget():
            return False
        agent.status = "paused"
        agent.paused_at = datetime.now(UTC)
        agent.pause_reason = "월 예산 초과"
        await self.agent_repository.save(agent)
        return True

    async def pause(self, command: PauseAgentCommand) -> AgentInfo:
        agent = await self.agent_repository.find_by_id(command.agent_id)
        if not agent or agent.company_id != command.company_id:
            raise PlatformError.AGENT_NOT_FOUND.exception()
        agent.status = "paused"
        agent.paused_at = datetime.now(UTC)
        agent.pause_reason = command.reason
        agent = await self.agent_repository.save(agent)
        return AgentInfo.from_domain(agent)
