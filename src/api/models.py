from pydantic import BaseModel
from typing import Optional
from datetime import datetime

class Basin(BaseModel):
    id: str
    name: str
    area_km2: float
    country: str
    annual_precip_mm: float

class Scenario(BaseModel):
    id: Optional[str] = None
    name: str
    basin_id: str
    climate_change_pct: float
    population_growth_pct: float
    irrigation_efficiency_pct: float

class SimulationResult(BaseModel):
    id: str
    scenario_id: str
    status: str
    created_at: datetime
    water_balance: dict = {}
