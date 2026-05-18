from fastapi import APIRouter
router = APIRouter(prefix="/api/simulation", tags=["simulation"])
simulations = []

@router.post("/run")
async def run_simulation(scenario_id: str):
    result = {"id": "sim-001", "scenario_id": scenario_id, "status": "running", "results": {}}
    simulations.append(result)
    return result

@router.get("/{sim_id}")
async def get_simulation(sim_id: str):
    for s in simulations:
        if s["id"] == sim_id: return s
    return {"status": "not_found"}
