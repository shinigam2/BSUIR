## @brief Единицы измерения для ингредиентов.
#  @details Перечисление поддерживает массу (граммы, килограммы),
#  объём (миллилитры, литры), а также штучный и упаковочный учёт.
#  Используется в классах Ingredient и StockItem для корректного отображения и расчётов.
from enum import Enum

class Unit(Enum):
    GRAM = "г"
    KILOGRAM = "кг"
    MILLILITER = "мл"
    LITER = "л"
    PIECE = "шт"
    PACKAGE = "уп."