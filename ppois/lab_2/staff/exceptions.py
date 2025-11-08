"""
Исключения, специфичные для модуля персонала.
"""

from exceptions import RestaurantError


class WorkerNotAssignedError(RestaurantError):
    """Работник не прикреплён к ресторану."""
    pass


class ShiftAlreadyStartedError(RestaurantError):
    """Попытка начать смену, когда она уже начата."""
    pass


class WorkerNotOnShiftError(RestaurantError):
    """Попытка завершить смену, когда работник не на смене."""
    pass


class InvalidQualificationError(RestaurantError):
    """Указан недопустимый уровень квалификации."""
    pass