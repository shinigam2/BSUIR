import pytest
from datetime import date, timedelta
from inventory.inventory import Inventory
from inventory.ingredient import Ingredient
from inventory.unit import Unit
from inventory.stock_item import StockItem
from inventory.supplier import Supplier
from inventory.delivery import Delivery, DeliveryItem


class TestIngredient:
    def test_ingredient_creation(self):
        ingredient = Ingredient("Помидоры", Unit.KILOGRAM)
        assert ingredient.name == "Помидоры"
        assert ingredient.unit == Unit.KILOGRAM
        assert hasattr(ingredient, 'id')
        assert isinstance(ingredient.id, int)


class TestStockItem:
    def test_stock_item_creation(self):
        ingredient = Ingredient("Сыр", Unit.GRAM)
        item = StockItem(ingredient, quantity=1000.0, min_stock_level=200.0)
        assert item.ingredient == ingredient
        assert item.quantity == 1000.0
        assert item.min_stock_level == 200.0

    def test_is_low_stock(self):
        ingredient = Ingredient("Мука", Unit.KILOGRAM)
        item = StockItem(ingredient, quantity=50.0, min_stock_level=100.0)
        assert item.is_low_stock()

    def test_is_not_low_stock(self):
        ingredient = Ingredient("Сахар", Unit.KILOGRAM)
        item = StockItem(ingredient, quantity=200.0, min_stock_level=100.0)
        assert not item.is_low_stock()

    def test_is_expired(self):
        ingredient = Ingredient("Молоко", Unit.LITER)
        yesterday = date.today() - timedelta(days=1)
        item = StockItem(ingredient, quantity=1.0, expiry_date=yesterday)
        assert item.is_expired()

    def test_is_not_expired(self):
        ingredient = Ingredient("Мёд", Unit.KILOGRAM)
        tomorrow = date.today() + timedelta(days=1)
        item = StockItem(ingredient, quantity=5.0, expiry_date=tomorrow)
        assert not item.is_expired()

    def test_consume(self):
        ingredient = Ingredient("Курица", Unit.KILOGRAM)
        item = StockItem(ingredient, quantity=10.0)
        item.consume(2.5)
        assert item.quantity == 7.5

    def test_consume_too_much_raises_error(self):
        ingredient = Ingredient("Грибы", Unit.GRAM)
        item = StockItem(ingredient, quantity=100.0)
        with pytest.raises(ValueError, match="Недостаточно"):
            item.consume(150.0)

    def test_add_stock(self):
        ingredient = Ingredient("Лук", Unit.KILOGRAM)
        item = StockItem(ingredient, quantity=5.0)
        item.add(3.0)
        assert item.quantity == 8.0


class TestInventory:
    @pytest.fixture
    def inventory(self):
        return Inventory()

    @pytest.fixture
    def chicken(self):
        return Ingredient("Курица", Unit.KILOGRAM)

    def test_add_stock_item(self, inventory, chicken):
        item = StockItem(chicken, quantity=10.0)
        inventory.add_stock_item(item)
        assert len(inventory.get_all_items()) == 1

    def test_find_item_by_ingredient(self, inventory, chicken):
        item = StockItem(chicken, quantity=5.0)
        inventory.add_stock_item(item)
        found = inventory.find_item_by_ingredient(chicken)
        assert found == item

    def test_find_nonexistent_item_returns_none(self, inventory):
        unknown = Ingredient("Тритоний", Unit.PIECE)
        found = inventory.find_item_by_ingredient(unknown)
        assert found is None

    def test_consume_ingredient(self, inventory, chicken):
        item = StockItem(chicken, quantity=8.0)
        inventory.add_stock_item(item)
        inventory.consume_ingredient(chicken, 3.0)
        assert item.quantity == 5.0

    def test_consume_nonexistent_ingredient_raises_error(self, inventory):
        unknown = Ingredient("Метеоритная пыль", Unit.GRAM)
        with pytest.raises(ValueError, match="отсутствует"):
            inventory.consume_ingredient(unknown, 1.0)

    def test_consume_expired_ingredient_raises_error(self, inventory):
        ingredient = Ingredient("Йогурт", Unit.PIECE)
        expired_item = StockItem(
            ingredient,
            quantity=5.0,
            expiry_date=date.today() - timedelta(days=1)
        )
        inventory.add_stock_item(expired_item)
        with pytest.raises(ValueError, match="просрочен"):
            inventory.consume_ingredient(ingredient, 1.0)

    def test_get_low_stock_items(self, inventory):
        cheese = Ingredient("Сыр", Unit.GRAM)
        flour = Ingredient("Мука", Unit.KILOGRAM)

        inventory.add_stock_item(StockItem(cheese, quantity=300.0, min_stock_level=500.0))  # низкий
        inventory.add_stock_item(StockItem(flour, quantity=10.0, min_stock_level=5.0))     # норма

        low_stock = inventory.get_low_stock_items()
        assert len(low_stock) == 1
        assert low_stock[0].ingredient == cheese


class TestDelivery:
    def test_delivery_creation(self):
        supplier = Supplier("Фермер Иванов")
        chicken = Ingredient("Курица", Unit.KILOGRAM)
        item = DeliveryItem(StockItem(chicken, 0), quantity=20.0)
        delivery = Delivery(supplier, [item])
        assert delivery.supplier == supplier
        assert len(delivery.items) == 1

    def test_receive_delivery(self):
        # Подготовка
        inventory = Inventory()
        supplier = Supplier("Поставщик")
        chicken = Ingredient("Курица", Unit.KILOGRAM)
        delivery_item = DeliveryItem(StockItem(chicken, 0), quantity=15.0)
        delivery = Delivery(supplier, [delivery_item])

        # Получение поставки
        delivery.receive(inventory)

        # Проверка
        items = inventory.get_all_items()
        assert len(items) == 1
        assert items[0].ingredient == chicken
        assert items[0].quantity == 15.0

    def test_receive_delivery_existing_ingredient(self):
        # Уже есть на складе
        inventory = Inventory()
        chicken = Ingredient("Курица", Unit.KILOGRAM)
        existing = StockItem(chicken, quantity=10.0)
        inventory.add_stock_item(existing)

        # Поставка
        supplier = Supplier("Поставщик")
        delivery_item = DeliveryItem(StockItem(chicken, 0), quantity=20.0)
        delivery = Delivery(supplier, [delivery_item])
        delivery.receive(inventory)

        # Проверка: должно быть 30 кг
        assert existing.quantity == 30.0