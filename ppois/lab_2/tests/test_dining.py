import pytest
from datetime import datetime
from dining.customer import Customer
from dining.table import Table
from dining.reservation import Reservation


class TestReservation:
    def test_reservation_creation(self):
        customer = Customer("Иван")
        table = Table(1, 4)
        time = datetime(2025, 6, 1, 19, 0)
        reservation = Reservation(customer, table, time)

        assert reservation.customer == customer
        assert reservation.table == table
        assert reservation.time == time
        assert reservation.is_completed is False

    def test_reservation_str(self):
        customer = Customer("Анна")
        table = Table(5, 2)
        time = datetime(2025, 6, 1, 20, 30)
        reservation = Reservation(customer, table, time)

        output = str(reservation)
        assert "Анна" in output
        assert "Стол 5" in output
        assert "20:30" in output