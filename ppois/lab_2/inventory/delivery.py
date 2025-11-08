from datetime import datetime
from typing import List
from inventory.inventory import Inventory
from inventory.supplier import Supplier
from inventory.stock_item import StockItem


class DeliveryItem:
    def __init__(self, stock_item: StockItem, quantity: float):
        self.stock_item = stock_item
        self.quantity = quantity


class Delivery:
    def __init__(self, supplier: Supplier, items: List[DeliveryItem]):
        self.supplier = supplier
        self.items = items
        self.delivery_date = datetime.now()

    def receive(self, inventory: 'Inventory'):
        """Принять поставку и обновить склад."""
        for delivery_item in self.items:
            existing = inventory.find_item_by_ingredient(
                delivery_item.stock_item.ingredient
            )
            if existing:
                existing.add(delivery_item.quantity)
            else:
                new_item = StockItem(
                    ingredient=delivery_item.stock_item.ingredient,
                    quantity=delivery_item.quantity
                )
                inventory.add_stock_item(new_item)
