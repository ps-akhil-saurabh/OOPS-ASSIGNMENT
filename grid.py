from typing import List, Dict
from energy_source import EnergySource
from battery import BatteryStorage

class PowerGrid:
    """
    Orchestrates energy generation, battery storage, and power distribution.
    This demonstrates:
    1. CLASSES & OBJECTS: Manages relations between EnergySource and BatteryStorage objects.
    2. POLYMORPHISM: Accesses the energy sources polymorphically via their interface.
    """
    
    def __init__(self, name: str, battery: BatteryStorage):
        """
        Initializes the power grid.
        
        Args:
            name: Identifier for the grid.
            battery: An instance of BatteryStorage representing the battery bank.
        """
        self.name = name
        self.battery = battery
        self.sources: List[EnergySource] = []
        
    def add_source(self, source: EnergySource):
        """
        Registers an energy source with the grid system.
        Ensures the source is a valid child of EnergySource.
        """
        if isinstance(source, EnergySource):
            self.sources.append(source)
            print(f"[Grid Setup] Registered source: {source.name} (Max Capacity: {source.max_capacity} kW)")
        else:
            raise TypeError("Error: Can only add instances that inherit from EnergySource!")
            
    def simulate_step(self, environmental_factors: dict, demand_kw: float) -> dict:
        """
        Simulates one operational interval (e.g. 1 hour) on the grid.
        
        Args:
            environmental_factors: Dict containing weather factors like sunlight_pct, cloud_cover_pct, wind_speed_mps.
            demand_kw: City load demand in kilowatts (kW) for this interval.
            
        Returns:
            dict: Performance metrics for this step.
        """
        # 1. Generate power from all sources polymorphically
        total_generation = 0.0
        generation_breakdown: Dict[str, float] = {}
        
        for source in self.sources:
            # We call generate_power. SolarPanel and WindTurbine process this differently
            gen = source.generate_power(environmental_factors)
            total_generation += gen
            generation_breakdown[source.name] = gen
            
        # 2. Compare supply vs demand
        net_power = total_generation - demand_kw
        battery_action = "Idle"
        battery_flow = 0.0
        shortage = 0.0
        curtailed = 0.0
        
        if net_power > 0.0:
            # Grid Surplus: Attempt to store excess power in battery
            excess_kwh = net_power
            curtailed_kwh = self.battery.charge(excess_kwh)
            battery_action = "Charging"
            battery_flow = excess_kwh - curtailed_kwh
            curtailed = curtailed_kwh
        elif net_power < 0.0:
            # Grid Deficit: Attempt to draw from battery
            deficit_kwh = abs(net_power)
            supplied_kwh = self.battery.discharge(deficit_kwh)
            battery_action = "Discharging"
            battery_flow = supplied_kwh
            
            # Determine if we had any grid blackout (unmet demand)
            shortage = deficit_kwh - supplied_kwh
            
        # 3. Assess status
        if shortage > 0.0:
            status_desc = f"CRITICAL: Deficit of {shortage:6.2f} kW not covered by battery!"
            stability_index = "UNSTABLE (Shortage)"
        elif curtailed > 0.0:
            status_desc = f"SURPLUS: Demand met. {curtailed:6.2f} kW excess power wasted (battery full)."
            stability_index = "STABLE (Surplus)"
        else:
            status_desc = "OPTIMAL: Demand satisfied by generation & battery backup."
            stability_index = "STABLE"
            
        return {
            "total_generation": round(total_generation, 2),
            "demand": round(demand_kw, 2),
            "net_power": round(net_power, 2),
            "generation_breakdown": generation_breakdown,
            "battery_action": battery_action,
            "battery_flow": round(battery_flow, 2),
            "battery_charge_kwh": self.battery.charge_kwh,
            "battery_charge_pct": self.battery.charge_percentage,
            "shortage": round(shortage, 2),
            "curtailed": round(curtailed, 2),
            "status_desc": status_desc,
            "stability_index": stability_index
        }
