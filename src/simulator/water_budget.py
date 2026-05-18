class WaterBudgetSimulator:
    def __init__(self):
        self.components = {}

    def calculate_budget(self, precip_mm, area_km2, evap_pct, runoff_pct, infiltration_pct):
        total_volume = precip_mm / 1000 * area_km2 * 1e6
        evap = total_volume * evap_pct / 100
        runoff = total_volume * runoff_pct / 100
        infiltration = total_volume * infiltration_pct / 100
        return {
            "total_volume_m3": total_volume,
            "evapotranspiration_m3": evap,
            "surface_runoff_m3": runoff,
            "groundwater_recharge_m3": infiltration,
            "balance_m3": total_volume - evap - runoff - infiltration
        }

    def apply_scenario(self, budget, climate_change_pct, population_growth_pct, irrigation_eff_pct):
        budget["evapotranspiration_m3"] *= (1 + climate_change_pct / 100 * 0.5)
        budget["surface_runoff_m3"] *= (1 + climate_change_pct / 100 * 0.3)
        budget["groundwater_recharge_m3"] *= (1 - climate_change_pct / 100 * 0.2)
        budget["balance_m3"] = budget["total_volume_m3"] - budget["evapotranspiration_m3"] - budget["surface_runoff_m3"] - budget["groundwater_recharge_m3"]
        return budget
