import pytest
from datetime import datetime
from delivery.address import Address
from delivery.courier import Courier
from delivery.delivery_order import DeliveryOrder, DeliveryStatus
from orders.order import Order, OrderStatus
from orders.order_item import OrderItem
from menu.dish import Dish
from dining.customer import Customer


class TestAddress:
    def test_address_creation(self):
        addr = Address(street="Ленина", building="10", apartment="5", city="Москва")
        assert addr.street == "Ленина"
        assert addr.building == "10"
        assert addr.apartment == "5"
        assert addr.city == "Москва"

    def test_address_str_with_apartment(self):
        addr = Address("Ленина", "10", "5")
        assert str(addr) == "Москва, ул. Ленина, д. 10, кв. 5"

    def test_address_str_without_apartment(self):
        addr = Address("Пушкина", "20")
        assert str(addr) == "Москва, ул. Пушкина, д. 20"


class TestCourier:
    def test_courier_inherits_worker(self):
        courier = Courier("Сергей", "доставка")
        assert courier._name == "Сергей"
        assert courier._area == "доставка"
        assert courier.role == "Курьер"

    def test_courier_shift_cycle(self, restaurant):
        courier = Courier("Анна", "доставка")
        restaurant.hire_worker(courier)
        assert not courier._is_working
        courier.start_shift()
        assert courier._is_working
        courier.end_shift()
        assert not courier._is_working

    def test_courier_prepare_for_work_junior(self, capsys):
        courier = Courier("Иван", "доставка", "junior")
        courier._prepare_for_work()
        captured = capsys.readouterr()
        assert "проверил сумку и зарядил телефон" in captured.out
        assert "забронировал парковку" not in captured.out

    def test_courier_prepare_for_work_senior(self, capsys):
        courier = Courier("Ольга", "доставка", "senior")
        courier._prepare_for_work()
        captured = capsys.readouterr()
        assert "забронировал парковку" in captured.out


class TestDeliveryOrder:
    @pytest.fixture
    def sample_order(self):
        """Создаём простой оплаченный заказ."""
        dish = Dish("Пицца", 600.0, 20)
        order = Order()
        order.add_item(OrderItem(dish))
        order.confirm()
        order.status = OrderStatus.SERVED
        order.mark_as_paid()
        return order

    @pytest.fixture
    def sample_address(self):
        return Address("Невского", "15", "10")

    def test_delivery_order_creation(self, sample_order, sample_address):
        delivery = DeliveryOrder(sample_order, sample_address)
        assert delivery.order == sample_order
        assert delivery.address == sample_address
        assert delivery.status == DeliveryStatus.CREATED
        assert delivery.courier is None
        assert isinstance(delivery.created_at, datetime)

    def test_assign_courier(self, sample_order, sample_address):
        delivery = DeliveryOrder(sample_order, sample_address)
        courier = Courier("Сергей", "доставка")

        delivery.assign_courier(courier)

        assert delivery.courier == courier
        assert delivery.status == DeliveryStatus.ASSIGNED

    def test_assign_courier_twice_raises_error(self, sample_order, sample_address):
        delivery = DeliveryOrder(sample_order, sample_address)
        courier1 = Courier("А", "доставка")
        courier2 = Courier("Б", "доставка")

        delivery.assign_courier(courier1)
        with pytest.raises(ValueError, match="уже обработанный заказ"):
            delivery.assign_courier(courier2)   

    def test_mark_picked_up(self, sample_order, sample_address):
        delivery = DeliveryOrder(sample_order, sample_address)
        courier = Courier("Сергей", "доставка")
        delivery.assign_courier(courier)

        delivery.mark_picked_up()

        assert delivery.status == DeliveryStatus.PICKED_UP

    def test_mark_picked_up_without_courier_raises_error(self, sample_order, sample_address):
        delivery = DeliveryOrder(sample_order, sample_address)
        with pytest.raises(ValueError, match="должен быть назначен курьер"):
            delivery.mark_picked_up()

    def test_mark_delivered(self, sample_order, sample_address):
        delivery = DeliveryOrder(sample_order, sample_address)
        courier = Courier("Сергей", "доставка")
        delivery.assign_courier(courier)
        delivery.mark_picked_up()

        delivery.mark_delivered()

        assert delivery.status == DeliveryStatus.DELIVERED
        assert isinstance(delivery.delivered_at, datetime)

    def test_mark_delivered_without_pickup_raises_error(self, sample_order, sample_address):
        delivery = DeliveryOrder(sample_order, sample_address)
        courier = Courier("Сергей", "доставка")
        delivery.assign_courier(courier)
        with pytest.raises(ValueError, match="должен быть забран"):
            delivery.mark_delivered()

    def test_delivery_order_str(self, sample_order, sample_address):
        delivery = DeliveryOrder(sample_order, sample_address)
        output = str(delivery)
        assert "создан" in output
        assert "Невского" in output