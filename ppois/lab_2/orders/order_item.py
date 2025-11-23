from menu.dish import Dish
from orders.exceptions import DishNotAvailableError

## @brief Элемент заказа — одно блюдо с указанием количества.
#  @details Представляет позицию в заказе: связывает блюдо и его количество.
#  Проверяет доступность блюда при создании и рассчитывает общую стоимость позиции.
#  Используется в составе заказа (Order) для формирования итогового счёта.
class OrderItem:
    def __init__(self, dish: Dish, quantity: int = 1):
        if not dish.is_available:
            raise DishNotAvailableError(f"Блюдо '{dish.name}' недоступно")
        if quantity <= 0:
            raise ValueError("Количество должно быть положительным")
        self.dish = dish
        self.quantity = quantity

    def get_total_price(self) -> float:
        return self.dish.price * self.quantity

    def __str__(self):
        return f"{self.quantity}x {self.dish.name} ({self.get_total_price():.2f} руб.)"