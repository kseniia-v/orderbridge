from fastapi import HTTPException, status


class BaseAPIException(HTTPException):
    def __init__(self, status_code: int, detail: str):
        super().__init__(status_code=status_code, detail=detail)


class NotFound(BaseAPIException):
    def __init__(self, detail: str = ""):
        super().__init__(status_code=status.HTTP_404_NOT_FOUND, detail=detail)


class UpdateStatusConflict(BaseAPIException):
    def __init__(self, detail: str = ""):
        super().__init__(status_code=status.HTTP_409_CONFLICT, detail=detail)


class BusinessException(Exception):
    pass


class OrderNotFound(BusinessException):
    pass


class StatusTransitionError(BusinessException):
    pass




