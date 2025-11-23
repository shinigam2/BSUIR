## @brief Поставщик ингредиентов для ресторана.
#  @details Содержит название компании и контактную информацию (телефон, email и т.д.).
#  Используется в системе инвентаря для отслеживания источников поставок.
class Supplier:
    def __init__(self, name: str, contact: str = ""):
        self.name = name
        self.contact = contact

    def __str__(self):
        return self.name