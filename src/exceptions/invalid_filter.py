from .base import BaseError

class InvalidFilterError(BaseError):
    message = "invalid filter params"