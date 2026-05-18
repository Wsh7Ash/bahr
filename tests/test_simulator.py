import sys; sys.path.insert(0, "src/simulator")
from water_budget import WaterBudgetSimulator

def test_budget():
    sim = WaterBudgetSimulator()
    budget = sim.calculate_budget(250, 18400, 60, 20, 20)
    assert budget["total_volume_m3"] > 0
    assert abs(budget["evapotranspiration_m3"] + budget["surface_runoff_m3"] + budget["groundwater_recharge_m3"] - budget["total_volume_m3"]) < 1

def test_scenario():
    sim = WaterBudgetSimulator()
    budget = sim.calculate_budget(250, 18400, 60, 20, 20)
    result = sim.apply_scenario(budget, 10, 5, 20)
    assert "balance_m3" in result
