
from vehicle import Vehicle


class Track(Vehicle):
    """
    Concrete implementation of Vehicle representing a truck with trailers.

    Parameters
    ----------
    consumption_per_100km_per_trailer : float
        Base fuel consumption (liters per 100 km) **per trailer**.
    trailers : int
        Number of trailers attached to the truck.

    Notes
    -----
    - The total fuel consumption is directly proportional to the number of trailers.
    - New trucks start with an empty tank (0.0 L).
    """

    def __init__(self, consumption_per_100km_per_trailer: float, trailers: int) -> None:
        if consumption_per_100km_per_trailer <= 0:
            raise ValueError("consumption_per_100km_per_trailer must be positive")

        if trailers <= 0:
            raise ValueError("trailers count must be positive")

        self._base_consumption = float(consumption_per_100km_per_trailer)
        self._trailers = int(trailers)
        self._fuel = 0.0

    def fill_up(self, liters: int) -> None:
        """Add given liters of fuel to the tank."""
        if liters <= 0:
            raise ValueError("liters must be positive")
        self._fuel += float(liters)

    def drive(self, distance: float) -> float:
        """Drive for `distance` km and consume fuel accordingly."""
        if distance < 0:
            raise ValueError("distance must be non-negative")

        total_consumption = self._base_consumption * self._trailers
        needed = total_consumption * distance / 100.0

        if needed > self._fuel:
            raise ValueError(
                f"not enough fuel: need {needed:.3f} L, have {self._fuel:.3f} L"
            )

        self._fuel -= needed
        return needed

    def remaining_fuel(self) -> float:
        """Return how many liters of fuel are left in the tank."""
        return self._fuel
