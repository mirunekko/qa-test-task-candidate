import pytest
from car import Car


def test_car_starts_with_empty_tank():
    """Car should start with an empty tank (0.0 liters)."""
    car = Car(7.0)
    assert car.remaining_fuel() == 0.0


def test_fill_up_adds_fuel():
    """fill_up() should increase fuel amount by given liters."""
    car = Car(7.0)
    car.fill_up(50)
    assert car.remaining_fuel() == 50.0


def test_fill_up_rejects_zero_or_negative_values():
    """fill_up() should raise ValueError for zero or negative liters."""
    car = Car(7.0)
    with pytest.raises(ValueError):
        car.fill_up(0)
    with pytest.raises(ValueError):
        car.fill_up(-10)


@pytest.mark.parametrize(
    "consumption, start_fuel, distance, expected_used, expected_left",
    [
        (7.0, 80.0, 100.0, 7.0, 73.0),
        (7.0, 80.0, 250.0, 17.5, 62.5),
        (5.5, 20.0, 200.0, 11.0, 9.0),
    ],
)
def test_drive_consumes_correct_amount(consumption, start_fuel, distance, expected_used, expected_left):
    """drive() should consume correct fuel according to distance and consumption."""
    car = Car(consumption)
    car.fill_up(int(start_fuel))
    used = car.drive(distance)

    assert used == pytest.approx(expected_used, rel=1e-9, abs=1e-9)
    assert car.remaining_fuel() == pytest.approx(expected_left, rel=1e-9, abs=1e-9)


def test_drive_rejects_negative_distance():
    """drive() should raise ValueError for negative distance."""
    car = Car(7.0)
    car.fill_up(10)
    with pytest.raises(ValueError):
        car.drive(-1.0)


def test_drive_raises_if_not_enough_fuel():
    """drive() should raise ValueError if there is not enough fuel."""
    car = Car(10.0)
    car.fill_up(5)
    with pytest.raises(ValueError):
        car.drive(100.0)
    assert car.remaining_fuel() == 5.0


@pytest.mark.parametrize("bad_consumption", [0, -1, -0.1])
def test_constructor_validates_positive_consumption(bad_consumption):
    """Constructor should reject zero or negative consumption values."""
    with pytest.raises(ValueError):
        Car(bad_consumption)
