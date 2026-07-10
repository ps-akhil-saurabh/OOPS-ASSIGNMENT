from energy_source import SolarPanel, WindTurbine, mps_to_kmh
from battery import BatteryStorage
from grid import PowerGrid

def run_simulation():
    """
    Main runner function that sets up the entities, configures the grid,
    and runs a 24-hour simulation under varying load and environmental conditions.
    Demonstrates standard function usage and OOP integration.
    """
    print("=" * 90)
    print("        RENEWABLE ENERGY GRID CONTROLLER SIMULATION (OOP DEMONSTRATION)")
    print("=" * 90)

    # 1. Instantiate BatteryStorage (Encapsulation)
    # Capacity: 600 kWh, Max charge/discharge rate: 150 kW
    battery = BatteryStorage(capacity_kwh=600.0, max_charge_rate_kw=150.0)
    
    # Showcase Encapsulation: Accessing getter property
    print(f"[Init] Created Battery Storage with capacity of {battery.capacity_kwh} kWh.")
    
    # Showcase Encapsulation: Modifying via setter property
    # Let's seed the battery to be half charged (300 kWh) for the start of simulation
    battery.charge_kwh = 300.0
    print(f"[Init] Seeded battery charge level to: {battery.charge_kwh} kWh ({battery.charge_percentage}%)\n")

    # 2. Instantiate PowerGrid (Classes and Objects)
    grid = PowerGrid(name="Metropolis EcoGrid", battery=battery)

    # 3. Instantiate and register Energy Sources (Inheritance & Abstraction)
    solar_alpha = SolarPanel(name="Alpha Solar Farm", max_capacity=200.0, efficiency_rating=0.88)
    solar_beta = SolarPanel(name="Beta Rooftops", max_capacity=100.0, efficiency_rating=0.80)
    wind_ridge_1 = WindTurbine(name="Ridge Turbine #1", max_capacity=120.0, min_wind_speed=3.0, max_wind_speed=25.0)
    wind_ridge_2 = WindTurbine(name="Ridge Turbine #2", max_capacity=120.0, min_wind_speed=3.5, max_wind_speed=22.0)

    grid.add_source(solar_alpha)
    grid.add_source(solar_beta)
    grid.add_source(wind_ridge_1)
    grid.add_source(wind_ridge_2)
    print("-" * 90)

    # 4. Simulation timeline (24 hours)
    # Format: Hour -> (sunlight_pct, cloud_cover_pct, wind_speed_mps, demand_kw)
    sim_timeline = {
        0:  {"sunlight": 0.0,   "cloud": 10.0, "wind_speed": 4.5,  "demand": 140.0}, # Late night
        1:  {"sunlight": 0.0,   "cloud": 10.0, "wind_speed": 4.0,  "demand": 120.0},
        2:  {"sunlight": 0.0,   "cloud": 15.0, "wind_speed": 3.8,  "demand": 110.0},
        3:  {"sunlight": 0.0,   "cloud": 20.0, "wind_speed": 3.0,  "demand": 100.0},
        4:  {"sunlight": 0.0,   "cloud": 25.0, "wind_speed": 2.5,  "demand": 100.0}, # Turbine shut down threshold check
        5:  {"sunlight": 0.0,   "cloud": 20.0, "wind_speed": 3.2,  "demand": 110.0},
        6:  {"sunlight": 10.0,  "cloud": 30.0, "wind_speed": 5.0,  "demand": 150.0}, # Sunrise
        7:  {"sunlight": 35.0,  "cloud": 40.0, "wind_speed": 6.5,  "demand": 190.0},
        8:  {"sunlight": 60.0,  "cloud": 20.0, "wind_speed": 7.0,  "demand": 240.0}, # Morning work surge
        9:  {"sunlight": 80.0,  "cloud": 15.0, "wind_speed": 8.0,  "demand": 270.0},
        10: {"sunlight": 90.0,  "cloud": 10.0, "wind_speed": 9.5,  "demand": 280.0},
        11: {"sunlight": 100.0, "cloud": 10.0, "wind_speed": 10.0, "demand": 290.0}, # Peak solar hours
        12: {"sunlight": 100.0, "cloud": 15.0, "wind_speed": 11.5, "demand": 300.0},
        13: {"sunlight": 95.0,  "cloud": 20.0, "wind_speed": 12.5, "demand": 290.0},
        14: {"sunlight": 85.0,  "cloud": 35.0, "wind_speed": 9.0,  "demand": 280.0},
        15: {"sunlight": 70.0,  "cloud": 40.0, "wind_speed": 8.2,  "demand": 270.0},
        16: {"sunlight": 45.0,  "cloud": 45.0, "wind_speed": 7.5,  "demand": 290.0}, # Evening residential peak begins
        17: {"sunlight": 20.0,  "cloud": 50.0, "wind_speed": 8.5,  "demand": 330.0},
        18: {"sunlight": 5.0,   "cloud": 45.0, "wind_speed": 10.0, "demand": 360.0}, # Peak residential demand
        19: {"sunlight": 0.0,   "cloud": 40.0, "wind_speed": 11.5, "demand": 320.0},
        20: {"sunlight": 0.0,   "cloud": 30.0, "wind_speed": 12.0, "demand": 260.0},
        21: {"sunlight": 0.0,   "cloud": 25.0, "wind_speed": 9.0,  "demand": 220.0},
        22: {"sunlight": 0.0,   "cloud": 15.0, "wind_speed": 7.0,  "demand": 180.0},
        23: {"sunlight": 0.0,   "cloud": 10.0, "wind_speed": 5.5,  "demand": 150.0}
    }

    # Header for hourly log
    print(f"{'Hour':<6} | {'Solar(kW)':<9} | {'Wind(kW)':<9} | {'Gen(kW)':<8} | {'Load(kW)':<8} | {'Battery Flow':<14} | {'Bat SoC':<8} | {'Grid Stability':<15}")
    print("-" * 90)

    total_curtailed = 0.0
    total_shortage = 0.0

    for hour, metrics in sim_timeline.items():
        # Prepare environmental inputs
        env = {
            "sunlight_pct": metrics["sunlight"],
            "cloud_cover_pct": metrics["cloud"],
            "wind_speed_mps": metrics["wind_speed"]
        }
        
        # Simulate step
        report = grid.simulate_step(environmental_factors=env, demand_kw=metrics["demand"])
        
        # Accumulate stats
        total_curtailed += report["curtailed"]
        total_shortage += report["shortage"]
        
        # Breakdown solar vs wind generation using object type checks
        solar_gen = 0.0
        wind_gen = 0.0
        for source in grid.sources:
            gen = report["generation_breakdown"][source.name]
            if isinstance(source, SolarPanel):
                solar_gen += gen
            elif isinstance(source, WindTurbine):
                wind_gen += gen
        
        # Determine battery flow message
        bat_act = report["battery_action"]
        bat_flow = report["battery_flow"]
        if bat_act == "Charging":
            bat_flow_str = f"+{bat_flow:5.1f} kW"
        elif bat_act == "Discharging":
            bat_flow_str = f"-{bat_flow:5.1f} kW"
        else:
            bat_flow_str = "  0.0 kW"
            
        print(f"{hour:02d}:00  | {solar_gen:9.1f} | {wind_gen:9.1f} | {report['total_generation']:8.1f} | {report['demand']:8.1f} | {bat_flow_str:<14} | {report['battery_charge_pct']:6.1f}% | {report['stability_index']:<15}")

    print("=" * 90)
    print("                          24-HOUR SIMULATION SUMMARY")
    print("=" * 90)
    
    # Standalone helper function call (conversion m/s to kmh)
    max_wind_speed_mps = max(m["wind_speed"] for m in sim_timeline.values())
    max_wind_speed_kmh = mps_to_kmh(max_wind_speed_mps)
    
    print(f"Grid Name:               {grid.name}")
    print(f"Total Sources Monitored: {len(grid.sources)}")
    print(f"Final Battery Status:    {battery.get_status()}")
    print(f"Total Power Curtailment: {total_curtailed:.2f} kWh (Wasted due to full battery)")
    print(f"Total Grid Deficit:      {total_shortage:.2f} kWh (Blackout intervals)")
    print(f"Max Wind Speed Observed: {max_wind_speed_mps} m/s ({max_wind_speed_kmh} km/h)")
    
    if total_shortage == 0:
        print("\nSUCCESS: The Metropolis EcoGrid successfully met 100% of community energy demand!")
    else:
        print(f"\nWARNING: The Metropolis EcoGrid failed to satisfy full load. Shortage of {total_shortage:.2f} kWh occurred.")
    print("=" * 90)

if __name__ == "__main__":
    run_simulation()
