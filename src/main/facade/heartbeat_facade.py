from uuid import UUID

from src.main.domain.platform.heartbeat.adapter import Adapter, AdapterContext, AdapterResult
from src.main.service.platform.agent.agent_service import AgentService
from src.main.service.platform.heartbeat.activity_log_service import ActivityLogService
from src.main.service.platform.heartbeat.heartbeat_run_info import HeartbeatRunInfo
from src.main.service.platform.heartbeat.heartbeat_run_service import HeartbeatRunService
from src.main.domain.platform.issue.issue import IssueStatus
from src.main.service.platform.issue.issue_command import UpdateIssueCommand
from src.main.service.platform.issue.issue_info import IssueInfo
from src.main.service.platform.issue.issue_service import IssueService
from src.main.support.ws_manager import ws_manager


class HeartbeatFacade:
    def __init__(
        self,
        agent_service: AgentService,
        issue_service: IssueService,
        run_service: HeartbeatRunService,
        activity_log_service: ActivityLogService,
        adapter: Adapter,
    ) -> None:
        self.agent_service = agent_service
        self.issue_service = issue_service
        self.run_service = run_service
        self.activity_log_service = activity_log_service
        self.adapter = adapter

    async def run(self, agent_id: UUID, company_id: UUID) -> HeartbeatRunInfo:
        run = await self.run_service.create(agent_id)

        # 1. 예산 초과 → 거부
        if await self.agent_service.enforce_budget(agent_id):
            return await self._reject(run, agent_id, company_id)

        # 2. 처리할 이슈 없음 → idle
        issue = await self.issue_service.checkout(agent_id, run.id)
        if issue is None:
            return await self._idle(run, agent_id, company_id)

        # 3. 이슈 실행
        return await self._execute(run, issue, agent_id, company_id)

    # --- 종료 경로 ---

    async def _reject(self, run: HeartbeatRunInfo, agent_id: UUID, company_id: UUID) -> HeartbeatRunInfo:
        run = await self.run_service.reject(run.id, "월 예산 초과로 실행 거부")
        await self._log(agent_id, "run.rejected", "heartbeat_run", run.id, company_id)
        await self._broadcast(company_id, run)
        return run

    async def _idle(self, run: HeartbeatRunInfo, agent_id: UUID, company_id: UUID) -> HeartbeatRunInfo:
        run = await self.run_service.complete(run.id, output="idle")
        await self._log(agent_id, "run.idle", "heartbeat_run", run.id, company_id)
        await self._broadcast(company_id, run)
        return run

    async def _execute(
        self, run: HeartbeatRunInfo, issue: IssueInfo, agent_id: UUID, company_id: UUID
    ) -> HeartbeatRunInfo:
        run = await self.run_service.start(run.id, issue.id)
        await self._broadcast(company_id, run, issue_id=issue.id)

        result = await self.adapter.execute(
            AdapterContext(
                run_id=run.id,
                issue_id=issue.id,
                issue_title=issue.title,
                issue_description=issue.description,
            )
        )

        run = await self._apply_result(run, issue, result, company_id)
        await self._log(agent_id, f"run.{result.outcome}", "issue", issue.id, company_id, {"run_id": str(run.id)})
        await self._broadcast(company_id, run, issue_id=issue.id)
        return run

    async def _apply_result(
        self, run: HeartbeatRunInfo, issue: IssueInfo, result: AdapterResult, company_id: UUID
    ) -> HeartbeatRunInfo:
        if result.outcome == "completed":
            await self._update_issue_status(company_id, issue.id, "done")
            return await self.run_service.complete(run.id, output="done", cost_cents=result.cost_cents)
        if result.outcome == "needs_approval":
            await self._update_issue_status(company_id, issue.id, "in_review")
            return await self.run_service.complete(run.id, output="needs_approval", cost_cents=result.cost_cents)
        return await self.run_service.fail(run.id, error=result.error or "알 수 없는 오류")

    # --- 공통 헬퍼 ---

    async def _update_issue_status(self, company_id: UUID, issue_id: UUID, status: IssueStatus) -> None:
        await self.issue_service.update(
            UpdateIssueCommand(company_id=company_id, issue_id=issue_id, status=status)
        )

    async def _log(
        self, agent_id: UUID, action: str, target_type: str, target_id: UUID, company_id: UUID,
        payload: dict | None = None,
    ) -> None:
        await self.activity_log_service.record(
            actor_type="agent",
            actor_id=agent_id,
            action=action,
            target_type=target_type,
            target_id=target_id,
            payload={**(payload or {}), "company_id": str(company_id)},
        )

    async def _broadcast(self, company_id: UUID, run: HeartbeatRunInfo, issue_id: UUID | None = None) -> None:
        data = {
            "type": "run_updated",
            "run_id": str(run.id),
            "status": run.status,
            "output": run.output,
        }
        if issue_id is not None:
            data["issue_id"] = str(issue_id)
        await ws_manager.broadcast(company_id, data)
