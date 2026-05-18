from fastapi import APIRouter
router = APIRouter(prefix="/api/analytics", tags=["analytics"])

@router.get("/water-budget/{basin_id}")
async def get_water_budget(basin_id: str):
    return {"basin_id": basin_id, "inflows": 2500000000, "outflows": 1800000000, "net": 700000000, "unit": "m3/year"}
