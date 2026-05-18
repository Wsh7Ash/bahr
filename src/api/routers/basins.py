from fastapi import APIRouter, HTTPException
from models import Basin

router = APIRouter(prefix="/api/basins", tags=["basins"])
BASINS = [
    {"id": "jordan", "name": "Jordan River Basin", "area_km2": 18400, "country": "Jordan", "annual_precip_mm": 250},
    {"id": "tigris", "name": "Tigris-Euphrates", "area_km2": 879000, "country": "Iraq", "annual_precip_mm": 200},
    {"id": "nile", "name": "Nile Basin", "area_km2": 3349000, "country": "Egypt/Sudan", "annual_precip_mm": 600},
]

@router.get("")
async def list_basins():
    return {"basins": BASINS}

@router.get("/{basin_id}")
async def get_basin(basin_id: str):
    for b in BASINS:
        if b["id"] == basin_id: return b
    raise HTTPException(404, "Basin not found")
