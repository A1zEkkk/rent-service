from core.ext.base import AppError

class AlreadyExistsError(AppError):
    pass

class NotFoundError(AppError):
    pass