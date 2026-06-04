from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse
from src.main.support.exception.business_exception import BusinessException


def register_exception_handlers(app: FastAPI) -> None:
    @app.exception_handler(BusinessException)
    async def business_exception_handler(request: Request, e: BusinessException) -> JSONResponse:
        return JSONResponse(
            status_code=e.status.value,
            content={
                "http_status_code": e.status.value,
                "message": e.message,
                "data": None,
            },
        )
