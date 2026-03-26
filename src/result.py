from typing import Any

class Result[T: Any]:
    def __init__(self, value: T, exception: Exception | None = None):
        self.value = value
        self.exception = exception

    def __bool__(self) -> bool:
        return True if self.value else False
