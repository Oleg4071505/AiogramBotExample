from .base import BaseError

class NotFoundError(BaseError):
    message = "object not found"