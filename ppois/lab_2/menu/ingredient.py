from enum import Enum

## @brief Единицы измерения для ингредиентов в меню.
#  @details Перечисление поддерживает массу (граммы, килограммы),
#  объём (миллилитры, литры) и штучный учёт.
#  Используется при описании состава блюд.
class Unit(Enum):
    GRAM = "г"
    KILOGRAM = "кг"
    MILLILITER = "мл"
    LITER = "л"
    PIECE = "шт"


## @brief Ингредиент, используемый в составе блюд меню.
#  @details Содержит название и единицу измерения.
#  Поддерживает сравнение и хеширование по названию,
#  что позволяет использовать его в коллекциях (например, set).
class Ingredient:
    def __init__(self, name: str, unit: Unit = Unit.PIECE):
        self.name = name
        self.unit = unit

    def __str__(self):
        return self.name

    def __eq__(self, other):
        return isinstance(other, Ingredient) and self.name == other.name

    def __hash__(self):
        return hash(self.name)