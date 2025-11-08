"""
Ингредиент для приготовления блюд.
"""

from enum import Enum

class Unit(Enum):
    GRAM = "г"
    KILOGRAM = "кг"
    MILLILITER = "мл"
    LITER = "л"
    PIECE = "шт"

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