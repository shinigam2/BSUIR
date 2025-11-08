"""
Исключения, специфичные для модуля заказов.
"""

from exceptions import RestaurantError


class OrderNotPaidError(RestaurantError):
    """Попытка завершить заказ без оплаты."""
    pass


class DishNotAvailableError(RestaurantError):
    """Попытка добавить недоступное блюдо в заказ."""
    pass


class InvalidOrderStatusError(RestaurantError):
    """Операция над заказом в неподходящем статусе."""
    pass