from abc import ABC, abstractmethod
from typing import Optional
from staff.exceptions import (
    ShiftAlreadyStartedError,
    WorkerNotOnShiftError,
    WorkerNotAssignedError,
    InvalidQualificationError
)

## @brief Абстрактный базовый класс для всех работников ресторана.
#  @details Определяет общий интерфейс управления сменами, квалификацией и привязкой к ресторану.
#  Поддерживает три уровня квалификации: junior, middle, senior.
#  Обеспечивает валидацию состояния смены и логирование активности через ресторан.
#  Конкретные роли (официант, повар и т.д.) должны реализовать абстрактные методы.
class Worker(ABC):
    VALID_LEVELS = {"junior", "middle", "senior"}

    def __init__(self, name: str, area: str, level: str = "junior"):
        if level not in self.VALID_LEVELS:
            raise InvalidQualificationError(f"Недопустимый уровень квалификации: {level}")
        self._name = name
        self._area = area
        self._level = level
        self._is_working = False
        self._restaurant: Optional[Restaurant] = None  # ← ассоциация!

    def assign_to_restaurant(self, restaurant) -> None:  # тип без аннотации
            # Импортируем только когда нужно
            from restaurant import Restaurant
            if not isinstance(restaurant, Restaurant):
                raise ValueError("Ожидался объект Restaurant")
            self._restaurant = restaurant

    def _ensure_assigned(self) -> None:
        """Проверяет, что работник прикреплён к ресторану."""
        if self._restaurant is None:
            raise WorkerNotAssignedError(f"{self.role} {self._name} не прикреплён к ресторану")

    @property
    @abstractmethod
    def role(self) -> str:
        """Возвращает название роли (например, 'Официант')."""
        pass

    @abstractmethod
    def _prepare_for_work(self) -> None:
        """Подготовка к началу смены."""
        pass

    @abstractmethod
    def _finish_work(self) -> None:
        """Завершение смены."""
        pass

    def start_shift(self) -> None:
        self._ensure_assigned()
        if self._is_working:
            raise ShiftAlreadyStartedError(f"{self.role} {self._name} уже на смене")
        self._prepare_for_work()
        self._is_working = True
        self._restaurant.get_logger().log(f"{self.role} {self._name} начал смену в {self._area}")

    def end_shift(self) -> None:
        self._ensure_assigned()
        if not self._is_working:
            raise WorkerNotOnShiftError(f"{self.role} {self._name} не на смене")
        self._finish_work()
        self._is_working = False
        self._restaurant.get_logger().log(f"{self.role} {self._name} завершил смену")