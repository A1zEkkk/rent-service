from core.ext.base import ExternalServiceError


class ExternalServiceNotFoundError(ExternalServiceError):
    pass

class ExternalServiceBadRequestError(ExternalServiceError):
    pass

class ExternalSrviceTimeOutError(ExternalServiceError):
    pass