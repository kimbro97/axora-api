from typing import Generic, TypeVar
from pydantic import BaseModel

T = TypeVar("T")

DEFAULT_MESSAGE = "요청이 성공적으로 처리되었습니다."


class ApiResponse(BaseModel, Generic[T]):
    http_status_code: int
    message: str
    data: T | None = None

    @classmethod
    def ok(cls, data: T, message: str = DEFAULT_MESSAGE) -> "ApiResponse[T]":
        return cls(http_status_code=200, message=message, data=data)

    @classmethod
    def created(cls, data: T, message: str = DEFAULT_MESSAGE) -> "ApiResponse[T]":
        return cls(http_status_code=201, message=message, data=data)
