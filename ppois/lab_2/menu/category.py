from typing import List
from menu.dish import Dish
from exceptions import EntityNotFoundError

## @brief Категория блюд в меню ресторана.
#  @details Группирует блюда по типу (например, «Салаты», «Горячие блюда», «Десерты»).
#  Управляет списком блюд, проверяет их доступность и позволяет искать по названию.
#  Используется в составе полного меню ресторана.
class Category:
    def __init__(self, name: str):
        self.name = name
        self._dishes: List[Dish] = []

    def add_dish(self, dish: Dish):
        if not dish.is_available:
            raise ValueError(f"Нельзя добавить недоступное блюдо '{dish.name}' в категорию")
        self._dishes.append(dish)

    def get_dish_by_name(self, name: str) -> Dish:
        for dish in self._dishes:
            if dish.name == name:
                return dish
        raise EntityNotFoundError(f"Блюдо '{name}' не найдено в категории '{self.name}'")

    def list_available_dishes(self) -> List[Dish]:
        return [d for d in self._dishes if d.is_available]

    def __str__(self):
        return f"Категория: {self.name} ({len(self._dishes)} блюд)"