# Renewable Energy Grid Controller Simulation

A Python-based simulation demonstrating Object-Oriented Programming (OOP) concepts by modeling a smart energy grid controller managing renewable power generators (solar and wind) and storage batteries to meet dynamic municipal demand.

---

## 🌟 Core Features

- **Dynamic Weather Integration**: Simulates fluctuating sunlight intensity, cloud cover, and wind speeds.
- **Battery Optimization Logic**: Charges storage when generation exceeds demand, and draws from battery reserves during deficits.
- **System Stability Reporting**: Continuous logging of energy balance and alert systems for deficits (blackouts) or generation curtailments.
- **Full OOP Architecture**: Clean separation of concerns with reusable, modular components.

---

## 📂 Project Structure

```text
d:\OOPS ASSIGNMENT/
├── energy_source.py  # Abstraction, Inheritance, Polymorphism (Solar & Wind)
├── battery.py        # Encapsulation (Private attributes, Property getters/setters)
├── grid.py           # Classes & Objects Coordinator (Simulates energy flow)
├── main.py           # Entry point (Initializes objects and runs 24-hr cycle)
└── README.md         # Project documentation (this file)
```

---

## 💻 Python OOP Concepts Mapping

Here is how the project maps to the required OOP principles:

### 1. Classes and Objects
- **Definition**: Classes serve as blueprints for objects, combining state (attributes) and behavior (methods).
- **Implementation**:
  - We define blueprints like `SolarPanel`, `WindTurbine`, `BatteryStorage`, and `PowerGrid`.
  - In [main.py](file:///d:/OOPS%20ASSIGNMENT/main.py), we instantiate concrete objects from these blueprints (e.g., `solar_alpha`, `wind_ridge_1`, `battery`, and `grid`) and interact with them.

### 2. Abstraction
- **Definition**: Hiding complex details and showing only the essential features of an object.
- **Implementation**:
  - The [EnergySource](file:///d:/OOPS%20ASSIGNMENT/energy_source.py#L9-L38) class is defined as an **Abstract Base Class (ABC)** using Python’s `abc` module.
  - It exposes abstract methods `generate_power()` and `get_status()`. Any class that inherits from it must implement these methods, shielding the rest of the program from how power generation is calculated for specific technologies.

### 3. Inheritance
- **Definition**: The mechanism where a new class inherits properties and behaviors from an existing parent class.
- **Implementation**:
  - Concrete classes [SolarPanel](file:///d:/OOPS%20ASSIGNMENT/energy_source.py#L41-L86) and [WindTurbine](file:///d:/OOPS%20ASSIGNMENT/energy_source.py#L89-L149) inherit from the parent class `EnergySource`.
  - They invoke the parent class constructor using `super().__init__(name, max_capacity)` to initialize common variables.

### 4. Polymorphism
- **Definition**: The ability of different classes to respond to the same method call in their own unique way.
- **Implementation**:
  - Both `SolarPanel` and `WindTurbine` implement `generate_power()`.
  - In [grid.py](file:///d:/OOPS%20ASSIGNMENT/grid.py#L40-L49), the `PowerGrid` iterates over a list of generic `EnergySource` objects and calls `generate_power(environmental_factors)`. It does not need to know whether a source is a solar array or wind turbine; each object automatically executes its own specific calculations.

### 5. Encapsulation
- **Definition**: Restricting direct access to some of an object's components to prevent accidental modification of state.
- **Implementation**:
  - In [battery.py](file:///d:/OOPS%20ASSIGNMENT/battery.py), variables like capacity, charge level, and max charge rate are marked private using Python's double-underscore convention (e.g. `__charge_kwh`, `__capacity_kwh`).
  - We use `@property` decorator getters to expose these values safely.
  - A `@charge_kwh.setter` is implemented to perform input validation, ensuring the charge status cannot drop below `0` or exceed the battery's maximum storage limit.

### 6. Functions (Standalone & Methods)
- **Definition**: Modular blocks of code executing a specific sub-task.
- **Implementation**:
  - Standalone functions such as `mps_to_kmh(speed_mps)` are defined in [energy_source.py](file:///d:/OOPS%20ASSIGNMENT/energy_source.py#L3-L8) to perform calculations outside class structures.
  - Standard class methods (e.g., `run_simulation`, `simulate_step`, `charge`, `discharge`) contain structured logic to manage states.

---

## 🚀 How to Run the Program

1. Make sure you have **Python 3.6+** installed on your system.
2. Open your terminal or Command Prompt.
3. Navigate to the project folder `d:\OOPS ASSIGNMENT`:
   ```bash
   cd "d:\OOPS ASSIGNMENT"
   ```
4. Run the simulation script:
   ```bash
   python main.py
   ```

---

## 📊 Sample Output

Running the simulation will produce a visual console log similar to this:

```text
==========================================================================================
        RENEWABLE ENERGY GRID CONTROLLER SIMULATION (OOP DEMONSTRATION)
==========================================================================================
[Init] Created Battery Storage with capacity of 600.0 kWh.
[Init] Seeded battery charge level to: 300.0 kWh (50.0%)

[Grid Setup] Registered source: Alpha Solar Farm (Max Capacity: 200.0 kW)
[Grid Setup] Registered source: Beta Rooftops (Max Capacity: 100.0 kW)
[Grid Setup] Registered source: Ridge Turbine #1 (Max Capacity: 120.0 kW)
[Grid Setup] Registered source: Ridge Turbine #2 (Max Capacity: 120.0 kW)
------------------------------------------------------------------------------------------
Hour   | Solar(kW) | Wind(kW)  | Gen(kW)  | Load(kW) | Battery Flow   | Bat SoC  | Grid Stability 
------------------------------------------------------------------------------------------
00:00  |       0.0 |      17.2 |     17.2 |    140.0 | -122.8 kW      |   29.5%  | STABLE         
01:00  |       0.0 |      12.6 |     12.6 |    120.0 | -107.4 kW      |   11.6%  | STABLE         
02:00  |       0.0 |      10.8 |     10.8 |    110.0 | -99.2 kW       |    0.0%  | UNSTABLE (Shortage)
...
11:00  |     256.0 |     143.4 |    399.4 |    290.0 | +109.4 kW      |   51.5%  | STABLE         
12:00  |     244.0 |     199.1 |    443.1 |    300.0 | +143.1 kW      |   75.4%  | STABLE         
...
==========================================================================================
                          24-HOUR SIMULATION SUMMARY
==========================================================================================
Grid Name:               Metropolis EcoGrid
Total Sources Monitored: 4
Final Battery Status:    Battery Pack | Charge: 198.80 / 600.00 kWh ( 33.1%) | Max Rate: 150.0 kW
Total Power Curtailment: 0.00 kWh (Wasted due to full battery)
Total Grid Deficit:      158.40 kWh (Blackout intervals)
Max Wind Speed Observed: 12.5 m/s (45.0 km/h)

WARNING: The Metropolis EcoGrid failed to satisfy full load. Shortage of 158.40 kWh occurred.
==========================================================================================
```
