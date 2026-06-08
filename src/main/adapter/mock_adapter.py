import asyncio
import random

from src.main.domain.platform.heartbeat.adapter import AdapterContext, AdapterResult


class MockAdapter:
    async def execute(self, context: AdapterContext) -> AdapterResult:
        # 실제 LLM 호출 대신 랜덤 지연 후 결과 반환
        await asyncio.sleep(random.uniform(0.5, 2.0))

        outcome = random.choices(
            ["completed", "needs_approval", "failed"],
            weights=[70, 20, 10],
        )[0]

        if outcome == "completed":
            return AdapterResult(
                outcome="completed",
                cost_cents=random.randint(10, 100),
                notes=f"MockAdapter: '{context.issue_title}' 처리 완료",
            )
        if outcome == "needs_approval":
            return AdapterResult(
                outcome="needs_approval",
                cost_cents=random.randint(10, 50),
                notes=f"MockAdapter: '{context.issue_title}' 검토 필요",
            )
        return AdapterResult(
            outcome="failed",
            error="MockAdapter: 임의 실패 시뮬레이션",
        )
