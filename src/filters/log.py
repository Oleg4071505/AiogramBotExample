class LogFilter:
    """
    Простейший фильтр для логов. При создании указывайте маркер, 
    например [F] или [M] или [D], и логи с такими маркерами в 
    сообщении будут лететь в нужный файл.

    Если вы не укажете маркер, то все логи будут лететь в файл
    """
    def __init__(
        self,
        marker: str = "[M]"
    ) -> None:
        self.marker = marker

    def __call__(
        self, 
        record: dict
    ) -> bool:
        if self.marker in (message := record["message"]):
            record["message"] = message.replace(self.marker, "").strip()
            return True
        return False