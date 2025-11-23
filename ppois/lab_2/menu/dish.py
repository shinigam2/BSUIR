from typing import Set, List, Optional
from menu.ingredient import Ingredient
from menu.allergen import Allergen

## @brief Блюдо из меню ресторана.
#  @details Содержит название, цену, время готовки, список ингредиентов, 
#  аллергены и статус доступности. Используется для формирования заказов
#  и отображения в меню. Поддерживает динамическое добавление аллергенов
#  и проверку их наличия.
class Dish:
    def __init__(
        self,
        name: str,
        price: float,
        cooking_time_minutes: int,
        ingredients: List[Ingredient] = None,
        allergens: Set[Allergen] = None,
        is_available: bool = True
    ):
        if price <= 0:
            raise ValueError("Цена должна быть положительной")
        if cooking_time_minutes <= 0:
            raise ValueError("Время готовки должно быть положительным")

        self.name = name
        self.price = price
        self.cooking_time_minutes = cooking_time_minutes
        self.ingredients = ingredients or []
        self.allergens = allergens or set()
        self.is_available = is_available

    def add_allergen(self, allergen: Allergen):
        self.allergens.add(allergen)

    def has_allergen(self, allergen: Allergen) -> bool:
        return allergen in self.allergens

    def __str__(self):
        status = " (недоступно)" if not self.is_available else ""
        allergen_info = f" [Аллергены: {', '.join(str(a) for a in self.allergens)}]" if self.allergens else ""
        return f"{self.name} — {self.price} руб.{status}{allergen_info}"