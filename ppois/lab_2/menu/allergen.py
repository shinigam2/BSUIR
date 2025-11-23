## @brief Аллерген — компонент пищи, вызывающий аллергическую реакцию.
#  @details Используется для маркировки блюд в меню.
#  Поддерживает сравнение и хеширование по названию.
#  Предопределены стандартные аллергены: глютен, орехи, молочные продукты, моллюски.
class Allergen:
    def __init__(self, name: str):
        self.name = name

    def __str__(self):
        return self.name

    def __eq__(self, other):
        return isinstance(other, Allergen) and self.name == other.name

    def __hash__(self):
        return hash(self.name)

# Стандартные аллергены
## @brief Аллерген: глютен.
GLUTEN = Allergen("Глютен")
## @brief Аллерген: орехи.
NUTS = Allergen("Орехи")
## @brief Аллерген: молочные продукты.
DAIRY = Allergen("Молочные продукты")
## @brief Аллерген: моллюски.
SHELLFISH = Allergen("Моллюски")