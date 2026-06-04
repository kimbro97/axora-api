from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse
from sqlalchemy.exc import IntegrityError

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

    @app.exception_handler(IntegrityError)
    async def integrity_error_handler(request: Request, e: IntegrityError) -> JSONResponse:
        return JSONResponse(
            status_code=409,
            content={
                "http_status_code": 409,
                "message": "데이터 무결성 오류입니다. 참조하는 데이터가 존재하는지 확인해주세요.",
                "data": None,
            },
        )
