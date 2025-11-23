from inventory.unit import Unit

## @brief Ингредиент для приготовления блюд.
#  @details Представляет базовый продукт с уникальным идентификатором, названием и единицей измерения.
#  Используется в составе блюд и для учёта на складе.
#  Поддерживает сравнение и хеширование по уникальному ID.
class Ingredient:
    _id_counter = 0  # для генерации уникальных ID

    def __init__(self, name: str, unit: Unit):
        Ingredient._id_counter += 1
        self.id = Ingredient._id_counter
        self.name = name
        self.unit = unit

    def __eq__(self, other):
        return isinstance(other, Ingredient) and self.id == other.id

    def __hash__(self):
        return hash(self.id)

    def __str__(self):
        return self.name