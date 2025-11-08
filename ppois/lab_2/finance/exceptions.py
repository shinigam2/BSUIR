"""
Исключения для финансового модуля.
"""

from exceptions import RestaurantError


class InvalidCardNumberError(RestaurantError):
    """Неверный номер карты."""
    pass


class InvalidCVVError(RestaurantError):
    """Неверный CVV код."""
    pass


class CardExpiredError(RestaurantError):
    """Карта просрочена."""
    pass


class InsufficientFundsError(RestaurantError):
    """Недостаточно средств на счёте."""
    pass


class InvalidPasswordError(RestaurantError):
    """Неверный пароль для платежа."""
    pass