
from vehicle import Vehicle


class Car(Vehicle):
    """
    Concrete implementation of a Vehicle representing a car.

    Parameters
    ----------
    consumption_per_100km : float
        Fuel consumption in liters per 100 km.

    Notes
    -----
    - New cars start with an empty tank (`0.0` liters).
    - `drive()` reduces the internal fuel amount. If there is not enough fuel
      for the requested distance, a ValueError is raised and the fuel remains unchanged.
    """

    def __init__(self, consumption_per_100km: float) -> None:
        if consumption_per_100km <= 0:
            raise ValueError("consumption_per_100km must be positive")
        self._consumption = float(consumption_per_100km)
        self._fuel = 0.0

    def fill_up(self, liters: int) -> None:
        """Add `liters` of fuel into the tank. """
        if liters <= 0:
            raise ValueError("liters must be a positive integer")
        self._fuel += float(liters)

    def drive(self, distance: float) -> float:
        """Drive for `distance` kilometers and consume fuel accordingly. """
        if distance < 0:
            raise ValueError("distance must be non-negative")

        needed = self._consumption * distance / 100.0

        if needed > self._fuel:
            raise ValueError(
                f"not enough fuel: need {needed:.3f} L, have {self._fuel:.3f} L"
            )

        self._fuel -= needed
        return needed

    def remaining_fuel(self) -> float:
        """Return how many liters of fuel are left in the tank."""
        return self._fuel

