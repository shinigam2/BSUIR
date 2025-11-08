from datetime import datetime
from typing import List


class Logger:
    def __init__(self):
        self._logs: List[str] = []

    def log(self, message: str) -> None:
        """Добавляет запись в лог с временной меткой."""
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        full_message = f"[{timestamp}] {message}"
        self._logs.append(full_message)
        print(full_message)

    def get_logs(self) -> List[str]:
        """Возвращает все записи лога."""
        return self._logs.copy()