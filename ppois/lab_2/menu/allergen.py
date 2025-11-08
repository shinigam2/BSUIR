"""
Аллергены — для маркировки блюд.
"""

class Allergen:
    def __init__(self, name: str):
        self.name = name

    def __str__(self):
        return self.name

    def __eq__(self, other):
        return isinstance(other, Allergen) and self.name == other.name

    def __hash__(self):
        return hash(self.name)

# Стандартные аллергены (можно расширить)
GLUTEN = Allergen("Глютен")
NUTS = Allergen("Орехи")
DAIRY = Allergen("Молочные продукты")
SHELLFISH = Allergen("Моллюски")