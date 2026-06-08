from contextlib import asynccontextmanager
from fastapi import FastAPI
from src.main.infras.db.database import engine
from src.main.support.advice.exception_advice import register_exception_handlers
from src.main.interfaces.platform.company.company_router import router as company_router
from src.main.interfaces.platform.agent.agent_router import router as agent_router
from src.main.interfaces.platform.project.project_router import router as project_router
from src.main.interfaces.platform.goal.goal_router import router as goal_router
from src.main.interfaces.platform.issue.issue_router import router as issue_router
from src.main.interfaces.ws.ws_router import router as ws_router


@asynccontextmanager
async def lifespan(app: FastAPI):
    yield
    await engine.dispose()


app = FastAPI(lifespan=lifespan)

register_exception_handlers(app)

app.include_router(company_router, prefix="/api")
app.include_router(agent_router, prefix="/api")
app.include_router(project_router, prefix="/api")
app.include_router(goal_router, prefix="/api")
app.include_router(issue_router, prefix="/api")
app.include_router(ws_router)
