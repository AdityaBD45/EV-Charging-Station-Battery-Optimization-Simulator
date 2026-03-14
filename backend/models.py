from pydantic import BaseModel
from typing import List, Optional


class SimulationConfig(BaseModel):
    grid_limit: float = 800.0          # kW
    battery_capacity: float = 2000.0   # kWh
    initial_soc: float = 0.5           # 50%
    charging_power: float = 120.0      # kW per EV


class HourlyResult(BaseModel):
    hour: int
    ev_arrivals: int
    charging_demand: float
    grid_usage: float
    battery_discharge: float
    battery_charge: float
    battery_soc: float


class SimulationResult(BaseModel):
    max_demand: float
    grid_limit: float
    battery_required: float
    peak_hour: int
    total_energy_charged: float
    hourly_results: List[HourlyResult]
    graphs: List[str]
