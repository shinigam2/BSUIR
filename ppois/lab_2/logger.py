from datetime import datetime
from typing import List

## @brief Система логирования для RMS — централизованная запись событий.
#  @details Сохраняет все значимые действия в системе управления рестораном
#  с временной меткой в формате 'ГГГГ-ММ-ДД ЧЧ:ММ:СС'.
#  Поддерживает получение копии журнала для аудита или отладки.
#  Каждое сообщение автоматически выводится в консоль.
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