import pytest
from datetime import datetime
from restaurant import Restaurant
from dining.table import Table, InvalidOperationError
from dining.customer import Customer


class TestRestaurantIntegration:
    def test_get_free_table(self):
        rms = Restaurant("Test")
        rms.add_table(Table(1, 2))
        rms.add_table(Table(2, 4))
        
        free = rms.get_free_table(min_capacity=3)
        assert free.id == 2

    def test_get_free_table_no_capacity_raises_error(self):
        rms = Restaurant("Test")
        rms.add_table(Table(1, 2))
        with pytest.raises(Exception, match="Нет свободных столов"):
            rms.get_free_table(min_capacity=4)

    def test_table_occupy_and_release(self):
        table = Table(1, 4)
        customer = Customer("Иван")

        # Занять
        table.occupy(customer)
        assert table.is_occupied()

        # Повторная попытка → ошибка
        with pytest.raises(InvalidOperationError, match="уже занят"):
            table.occupy(customer)

        # Освободить
        table.release()
        assert not table.is_occupied()

        # Повторное освобождение → ошибка
        with pytest.raises(InvalidOperationError, match="уже свободен"):
            table.release()