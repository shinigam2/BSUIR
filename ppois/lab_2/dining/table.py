from dining.customer import Customer
from exceptions import InvalidOperationError


## @brief Столик в ресторане.
#  @details Представляет физический стол с уникальным ID, вместимостью и зоной размещения.
#  Поддерживает статус занятости и привязку к клиенту.
#  Может быть занят или освобождён с соответствующей валидацией.
class Table:
    def __init__(self, table_id: int, capacity: int, hall_name: str = "Основной зал"):
        if capacity <= 0:
            raise ValueError("Вместимость стола должна быть положительной")
        self.id = table_id
        self.capacity = capacity
        self.hall_name = hall_name
        self._is_occupied = False
        self._current_customer: Customer | None = None

    def occupy(self, customer: Customer) -> None:
        if self._is_occupied:
            raise InvalidOperationError(f"Стол {self.id} уже занят")
        self._is_occupied = True
        self._current_customer = customer

    def release(self) -> None:
        if not self._is_occupied:
            raise InvalidOperationError(f"Стол {self.id} уже свободен")
        self._is_occupied = False
        self._current_customer = None

    def is_occupied(self) -> bool:
        return self._is_occupied

    def __str__(self):
        status = "занят" if self._is_occupied else "свободен"
        return f"Стол {self.id} ({self.capacity} мест) — {status}"