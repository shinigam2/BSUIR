from typing import List, Optional
from inventory.stock_item import StockItem
from inventory.ingredient import Ingredient
from logger import Logger

## @brief Управление складом ресторана — центр инвентарной системы.
#  @details Хранит список позиций склада (StockItem), позволяет добавлять новые ингредиенты,
#  искать их по описанию, списывать при готовке, проверять остатки и контролировать
#  минимальные уровни запасов. Интегрируется с системой логирования.
class Inventory:
    def __init__(self):
        self._items: List[StockItem] = []
        self._logger = Logger()

    def add_stock_item(self, item: StockItem):
        self._items.append(item)
        self._logger.log(f"Добавлен на склад: {item}")

    def find_item_by_ingredient(self, ingredient: Ingredient) -> Optional[StockItem]:
        for item in self._items:
            if item.ingredient == ingredient:
                return item
        return None

    def consume_ingredient(self, ingredient: Ingredient, amount: float):
        item = self.find_item_by_ingredient(ingredient)
        if item is None:
            raise ValueError(f"Ингредиент {ingredient.name} отсутствует на складе")
        if item.is_expired():
            raise ValueError(f"Ингредиент {ingredient.name} просрочен!")
        item.consume(amount)
        self._logger.log(f"Израсходовано {amount}{ingredient.unit.value} {ingredient.name}")

    def get_low_stock_items(self) -> List[StockItem]:
        return [item for item in self._items if item.is_low_stock()]

    def get_all_items(self) -> List[StockItem]:
        return self._items.copy()