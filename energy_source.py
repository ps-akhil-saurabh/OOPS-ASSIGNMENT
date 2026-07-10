from abc import ABC, abstractmethod

def mps_to_kmh(speed_mps: float) -> float:
    """
    A standalone helper function to convert meters per second (m/s) to kilometers per hour (km/h).
    Demonstrates the use of standard functions outside of classes.
    """
    return round(speed_mps * 3.6, 2)

class EnergySource(ABC):
    """
    Abstract Base Class representing a generic renewable energy source.
    This demonstrates the OOP concept of ABSTRACTION by hiding implementation
    details and defining a common interface for all energy sources.
    """
    
    def __init__(self, name: str, max_capacity: float):
        """
        Initializes the energy source.
        
        Args:
            name: The name/identifier of the energy source (e.g. "Solar Array Alpha").
            max_capacity: The maximum power generation capacity in kilowatts (kW).
        """
        self.name = name
        self.max_capacity = max_capacity
        
    @abstractmethod
    def generate_power(self, environmental_factors: dict) -> float:
        """
        An abstract method that concrete subclasses must implement.
        Calculates and returns the generated power based on current environmental factors.
        """
        pass
        
    @abstractmethod
    def get_status(self) -> str:
        """
        An abstract method that concrete subclasses must implement.
        Returns a string representation of the current status of the source.
        """
        pass


class SolarPanel(EnergySource):
    """
    Represents a Solar Power Generation system.
    This demonstrates:
    1. INHERITANCE: Inherits name, max_capacity and the interface from EnergySource.
    2. POLYMORPHISM: Implements generate_power and get_status with solar-specific logic.
    """
    
    def __init__(self, name: str, max_capacity: float, efficiency_rating: float = 0.85):
        """
        Initializes solar panel parameters.
        
        Args:
            name: Name of the panel array.
            max_capacity: Max output capacity under ideal conditions (kW).
            efficiency_rating: System efficiency factor (0.0 to 1.0).
        """
        super().__init__(name, max_capacity)
        # Encapsulation: We store internal status variables
        self._efficiency_rating = efficiency_rating
        self._current_generation = 0.0
        
    def generate_power(self, environmental_factors: dict) -> float:
        """
        Polymorphic implementation of generate_power.
        Power generation depends on cloud cover and sunlight percentage.
        """
        sunlight = environmental_factors.get("sunlight_pct", 0.0)  # 0 to 100
        cloud_cover = environmental_factors.get("cloud_cover_pct", 0.0)  # 0 to 100
        
        # Bound variables between 0 and 100
        sunlight = max(0.0, min(100.0, sunlight))
        cloud_cover = max(0.0, min(100.0, cloud_cover))
        
        sunlight_factor = sunlight / 100.0
        cloud_factor = 1.0 - (cloud_cover / 100.0)
        
        # Calculate power generation
        self._current_generation = self.max_capacity * self._efficiency_rating * sunlight_factor * cloud_factor
        return round(self._current_generation, 2)
        
    def get_status(self) -> str:
        """
        Polymorphic implementation of get_status.
        """
        return f"Solar Array '{self.name}' | Generation: {self._current_generation:6.2f} kW / Max: {self.max_capacity:6.2f} kW (Eff: {self._efficiency_rating * 100:.0f}%)"


class WindTurbine(EnergySource):
    """
    Represents a Wind Power Generation turbine.
    This demonstrates:
    1. INHERITANCE: Inherits from EnergySource.
    2. POLYMORPHISM: Implements generate_power and get_status with wind-specific logic.
    """
    
    def __init__(self, name: str, max_capacity: float, min_wind_speed: float = 3.0, max_wind_speed: float = 25.0):
        """
        Initializes wind turbine operational thresholds.
        
        Args:
            name: Name of the wind turbine.
            max_capacity: Max output capacity (kW).
            min_wind_speed: Cut-in wind speed (m/s) below which no power is generated.
            max_wind_speed: Cut-out wind speed (m/s) above which turbine safety breaks activate.
        """
        super().__init__(name, max_capacity)
        self.min_wind_speed = min_wind_speed
        self.max_wind_speed = max_wind_speed
        self._current_generation = 0.0
        
    def generate_power(self, environmental_factors: dict) -> float:
        """
        Polymorphic implementation of generate_power.
        Power generation depends on wind speed (m/s).
        """
        wind_speed = environmental_factors.get("wind_speed_mps", 0.0)
        
        if wind_speed < self.min_wind_speed:
            # Below cut-in speed: blades don't spin
            self._current_generation = 0.0
        elif wind_speed > self.max_wind_speed:
            # Above cut-out speed: brake applied to protect turbine structure
            self._current_generation = 0.0
        else:
            # Power increases as wind speed increases up to a rated speed of 12.0 m/s
            rated_speed = 12.0
            if wind_speed >= rated_speed:
                self._current_generation = self.max_capacity
            else:
                # Quadratic generation scaling between cut-in and rated speed
                fraction = (wind_speed - self.min_wind_speed) / (rated_speed - self.min_wind_speed)
                self._current_generation = self.max_capacity * (fraction ** 2)
                
        return round(self._current_generation, 2)
        
    def get_status(self) -> str:
        """
        Polymorphic implementation of get_status.
        """
        return f"Wind Turbine '{self.name}' | Generation: {self._current_generation:6.2f} kW / Max: {self.max_capacity:6.2f} kW (Cut-in: {self.min_wind_speed}m/s, Cut-out: {self.max_wind_speed}m/s)"
