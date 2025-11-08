import pytest
from staff.roles import Waiter, Cook, Manager
from staff.exceptions import (
    ShiftAlreadyStartedError,
    WorkerNotOnShiftError,
    WorkerNotAssignedError,
    InvalidQualificationError
)
from restaurant import Restaurant


class TestWorker:
    def test_invalid_qualification_raises_error(self):
        with pytest.raises(InvalidQualificationError):
            Waiter("Анна", "зал", level="master")

    def test_start_shift_without_restaurant_raises_error(self):
        waiter = Waiter("Анна", "зал")
        with pytest.raises(WorkerNotAssignedError):
            waiter.start_shift()

    def test_start_shift_twice_raises_error(self):
        rms = Restaurant("Test")
        rms.open()
        waiter = Waiter("Анна", "зал")
        rms.hire_worker(waiter)
        waiter.start_shift()
        with pytest.raises(ShiftAlreadyStartedError):
            waiter.start_shift()

    def test_end_shift_when_not_working_raises_error(self):
        rms = Restaurant("Test")
        rms.open()
        waiter = Waiter("Анна", "зал")
        rms.hire_worker(waiter)
        with pytest.raises(WorkerNotOnShiftError):
            waiter.end_shift()

    def test_full_shift_cycle(self):
        rms = Restaurant("Test")
        rms.open()
        waiter = Waiter("Анна", "зал")
        rms.hire_worker(waiter)
        waiter.start_shift()
        assert waiter._is_working
        waiter.end_shift()
        assert not waiter._is_working

    def test_senior_waiter_extra_behavior(self, capsys):
        rms = Restaurant("Test")
        rms.open()
        waiter = Waiter("Иван", "зал", level="senior")
        rms.hire_worker(waiter)
        waiter.start_shift()
        captured = capsys.readouterr()
        assert "инструктаж" in captured.out