from inventory.ingredient import Ingredient
from inventory.unit import Unit
from datetime import date
from typing import Optional

## @brief Элемент склада — ингредиент с количеством, минимальным уровнем и сроком годности.
#  @details Представляет позицию на складе с учётом остатков, контрольного уровня запаса
#  и даты окончания срока годности. Поддерживает операции списания и пополнения,
#  а также проверку на низкий остаток и просроченность.
class StockItem:
    def __init__(
        self,
        ingredient: Ingredient,
        quantity: float,
        min_stock_level: float = 0.0,
        expiry_date: Optional[date] = None
    ):
        self.ingredient = ingredient
        self.quantity = quantity
        self.min_stock_level = min_stock_level
        self.expiry_date = expiry_date

    def is_low_stock(self) -> bool:
        return self.quantity <= self.min_stock_level

    def is_expired(self) -> bool:
        if self.expiry_date is None:
            return False
        return date.today() > self.expiry_date

    def consume(self, amount: float) -> None:
        if amount <= 0:
            raise ValueError("Расход должен быть положительным")
        if self.quantity < amount:
            raise ValueError(f"Недостаточно {self.ingredient.name} на складе")
        self.quantity -= amount

    def add(self, amount: float) -> None:
        if amount <= 0:
            raise ValueError("Пополнение должно быть положительным")
        self.quantity += amount

    def __str__(self):
        status = " (заканчивается!)" if self.is_low_stock() else ""
        expired = " [ПРОСРОЧЕН]" if self.is_expired() else ""
        return f"{self.ingredient.name}: {self.quantity}{self.ingredient.unit.value}{status}{expired}"