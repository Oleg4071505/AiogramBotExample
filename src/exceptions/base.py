class BaseError(Exception):
    message = "not entries"

    def __init__(
        self, 
        message: str = None
    ) -> None:
        if message:
            self.message = message
        super().__init__(self.message)

    def __str__(self):
        return f"{self.__class__.__name__}: {self.message}"