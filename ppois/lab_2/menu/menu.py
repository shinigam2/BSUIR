from typing import List, Optional
from menu.category import Category
from exceptions import EntityNotFoundError


## @brief Полное меню ресторана — коллекция категорий блюд.
#  @details Содержит список категорий (например, «Салаты», «Горячие блюда») и предоставляет
#  методы для поиска блюд по названию, добавления новых категорий и получения всех доступных блюд.
#  Является центральным элементом управления ассортиментом ресторана.
class Menu:
    def __init__(self, name: str = "Основное меню"):
        self.name = name
        self._categories: List[Category] = []

    def add_category(self, category: Category):
        self._categories.append(category)

    def get_category_by_name(self, name: str) -> Category:
        for cat in self._categories:
            if cat.name == name:
                return cat
        raise EntityNotFoundError(f"Категория '{name}' не найдена")

    def find_dish(self, dish_name: str) -> 'Dish':
        """Ищет блюдо по названию во всём меню."""
        for category in self._categories:
            try:
                return category.get_dish_by_name(dish_name)
            except EntityNotFoundError:
                continue
        raise EntityNotFoundError(f"Блюдо '{dish_name}' не найдено в меню")

    def list_all_dishes(self) -> List['Dish']:
        dishes = []
        for cat in self._categories:
            dishes.extend(cat.list_available_dishes())
        return dishes

    def __str__(self):
        return f"Меню '{self.name}' с {len(self._categories)} категориями"