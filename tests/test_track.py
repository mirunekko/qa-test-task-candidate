import pytest
from track import Track


def test_truck_starts_with_empty_tank():
    """Track should start with an empty tank (0.0 liters)."""
    truck = Track(15.0, 2)
    assert truck.remaining_fuel() == 0.0


def test_fill_up_adds_fuel():
    """fill_up() should increase fuel amount by given liters."""
    truck = Track(15.0, 2)
    truck.fill_up(200)
    assert truck.remaining_fuel() == 200.0


def test_fill_up_rejects_zero_or_negative_values():
    """fill_up() should raise ValueError for zero or negative liters."""
    truck = Track(15.0, 2)
    with pytest.raises(ValueError):
        truck.fill_up(0)
    with pytest.raises(ValueError):
        truck.fill_up(-1)


@pytest.mark.parametrize(
    "per_trailer, trailers, start_fuel, distance, expected_used, expected_left",
    [
        (15.0, 2, 300.0, 100.0, 30.0, 270.0),
        (12.0, 3, 400.0, 250.0, 90.0, 310.0),
    ],
)
def test_drive_consumes_correct_amount(per_trailer, trailers, start_fuel, distance, expected_used, expected_left):
    """drive() should consume correct fuel according to distance and consumption."""
    truck = Track(per_trailer, trailers)
    truck.fill_up(int(start_fuel))
    used = truck.drive(distance)
    assert used == pytest.approx(expected_used, rel=1e-9, abs=1e-9)
    assert truck.remaining_fuel() == pytest.approx(expected_left, rel=1e-9, abs=1e-9)


def test_drive_raises_if_not_enough_fuel():
    """drive() should raise ValueError if there is not enough fuel."""
    truck = Track(15.0, 2)  # общий расход 30 л/100 км
    truck.fill_up(10)
    with pytest.raises(ValueError):
        truck.drive(100.0)  # нужно 30 л
    assert truck.remaining_fuel() == 10.0


def test_drive_rejects_negative_distance():
    """drive() should consume correct fuel according to distance and consumption."""
    truck = Track(15.0, 2)
    truck.fill_up(100)
    with pytest.raises(ValueError):
        truck.drive(-1.0)


@pytest.mark.parametrize("bad_consumption", [0, -1, -0.5])
def test_constructor_validates_per_trailer(bad_consumption):
    """Constructor should reject zero or negative consumption values."""
    with pytest.raises(ValueError):
        Track(bad_consumption, 2)


@pytest.mark.parametrize("bad_trailers", [0, -1])
def test_constructor_validates_trailers(bad_trailers):
    """Constructor should reject zero or negative trailer values."""
    with pytest.raises(ValueError):
        Track(15.0, bad_trailers)
