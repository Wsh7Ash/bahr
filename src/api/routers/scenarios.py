from fastapi import APIRouter
from models import Scenario
router = APIRouter(prefix="/api/scenarios", tags=["scenarios"])
scenarios = []

@router.get("")
async def list_scenarios():
    return {"scenarios": scenarios}

@router.post("")
async def create_scenario(s: Scenario):
    scenarios.append(s)
    return {"status": "created", "scenario": s}
