from contextlib import asynccontextmanager
from fastapi import FastAPI
from src.main.infras.db.database import engine
from src.main.support.advice.exception_advice import register_exception_handlers


@asynccontextmanager
async def lifespan(app: FastAPI):
    yield
    await engine.dispose()

app = FastAPI(lifespan=lifespan)

register_exception_handlers(app)
