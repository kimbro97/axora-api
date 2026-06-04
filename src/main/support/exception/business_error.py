from enum import Enum
from http import HTTPStatus
from src.main.support.exception.business_exception import BusinessException


class BusinessError(Enum):
    PRODUCT_NOT_FOUND = (HTTPStatus.NOT_FOUND, "해당 상품을 찾을 수 없습니다.")

    def __init__(self, status: HTTPStatus, message: str):
        self.status = status
        self.message = message

    def exception(self) -> BusinessException:
        return BusinessException(self.status, self.message)
