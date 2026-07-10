class BatteryStorage:
    """
    Represents a Central Battery Storage unit for the grid.
    This demonstrates the OOP concept of ENCAPSULATION.
    
    By making charge state and capacity attributes private (prefixed with __)
    and exposing them through properties, we protect the internal state. 
    This prevents users of the class from directly modifying values to illegal states
    (e.g., negative charge or exceeding maximum capacity).
    """
    
    def __init__(self, capacity_kwh: float, max_charge_rate_kw: float):
        """
        Initializes the battery.
        
        Args:
            capacity_kwh: Total energy storage capacity in kilowatt-hours (kWh).
            max_charge_rate_kw: Maximum rate of charge or discharge in kilowatts (kW).
        """
        self.__capacity_kwh = capacity_kwh  # Private attribute
        self.__max_charge_rate_kw = max_charge_rate_kw  # Private attribute
        self.__charge_kwh = 0.0  # Private attribute (starts empty)
        
    @property
    def capacity_kwh(self) -> float:
        """
        Getter property for capacity.
        Read-only since there is no setter.
        """
        return self.__capacity_kwh
        
    @property
    def max_charge_rate_kw(self) -> float:
        """
        Getter property for max charge/discharge rate.
        Read-only.
        """
        return self.__max_charge_rate_kw
        
    @property
    def charge_kwh(self) -> float:
        """
        Getter property for the current charge level.
        """
        return self.__charge_kwh
        
    @charge_kwh.setter
    def charge_kwh(self, amount: float):
        """
        Setter property for the current charge level.
        Enforces internal constraints to protect battery health.
        """
        if amount < 0.0:
            self.__charge_kwh = 0.0
        elif amount > self.__capacity_kwh:
            self.__charge_kwh = self.__capacity_kwh
        else:
            self.__charge_kwh = round(amount, 2)
            
    @property
    def charge_percentage(self) -> float:
        """
        Helper property to calculate and return the charge percentage.
        """
        if self.__capacity_kwh == 0:
            return 0.0
        return round((self.__charge_kwh / self.__capacity_kwh) * 100, 1)
        
    def charge(self, energy_kwh: float) -> float:
        """
        Charges the battery with a specified amount of energy (kWh).
        Limits the rate of charge according to max_charge_rate_kw.
        
        Returns:
            float: The excess energy (kWh) that could not be stored.
        """
        # Limit charge per step to maximum allowed rate
        allowed_charge = min(energy_kwh, self.__max_charge_rate_kw)
        unallowed_excess = energy_kwh - allowed_charge
        
        previous_charge = self.charge_kwh
        # The setter validation executes transparently here
        self.charge_kwh += allowed_charge
        
        actual_absorbed = self.charge_kwh - previous_charge
        overfill_excess = allowed_charge - actual_absorbed
        
        total_excess = unallowed_excess + overfill_excess
        return round(total_excess, 2)
        
    def discharge(self, energy_needed_kwh: float) -> float:
        """
        Draws energy from the battery to meet load requirements.
        Limits the rate of discharge according to max_charge_rate_kw.
        
        Returns:
            float: The actual energy (kWh) supplied to the grid.
        """
        # Limit discharge per step to maximum allowed rate
        allowed_draw = min(energy_needed_kwh, self.__max_charge_rate_kw)
        
        previous_charge = self.charge_kwh
        self.charge_kwh -= allowed_draw
        
        # Calculate exactly how much power was drawn
        actual_drawn = previous_charge - self.charge_kwh
        return round(actual_drawn, 2)
        
    def get_status(self) -> str:
        """
        Returns a formatted status summary of the battery.
        """
        return (f"Battery Pack | Charge: {self.charge_kwh:6.2f} / {self.capacity_kwh:6.2f} kWh "
                f"({self.charge_percentage:5.1f}%) | Max Rate: {self.max_charge_rate_kw:5.1f} kW")
