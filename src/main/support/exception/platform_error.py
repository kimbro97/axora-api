from enum import Enum
from http import HTTPStatus

from src.main.support.exception.business_exception import BusinessException


class PlatformError(Enum):
    COMPANY_NOT_FOUND = (HTTPStatus.NOT_FOUND, "회사를 찾을 수 없습니다.")
    COMPANY_SLUG_DUPLICATE = (HTTPStatus.CONFLICT, "이미 사용 중인 slug입니다.")
    AGENT_NOT_FOUND = (HTTPStatus.NOT_FOUND, "에이전트를 찾을 수 없습니다.")
    PROJECT_NOT_FOUND = (HTTPStatus.NOT_FOUND, "프로젝트를 찾을 수 없습니다.")
    GOAL_NOT_FOUND = (HTTPStatus.NOT_FOUND, "골을 찾을 수 없습니다.")
    ISSUE_NOT_FOUND = (HTTPStatus.NOT_FOUND, "이슈를 찾을 수 없습니다.")
    ISSUE_INVALID_TRANSITION = (HTTPStatus.BAD_REQUEST, "유효하지 않은 상태 전이입니다.")
    RUN_NOT_FOUND = (HTTPStatus.NOT_FOUND, "실행 기록을 찾을 수 없습니다.")

    def __init__(self, status: HTTPStatus, message: str):
        self.status = status
        self.message = message

    def exception(self) -> BusinessException:
        return BusinessException(self.status, self.message)
