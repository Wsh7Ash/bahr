import os, json

base = r'F:\prjs\Projects\projects8\bahr'
dirs = ['src/api', 'src/frontend', 'src/simulator', 'src/models', 'configs', 'tests', 'data']
for d in dirs:
    os.makedirs(os.path.join(base, d), exist_ok=True)

def w(path, content):
    full = os.path.join(base, path)
    os.makedirs(os.path.dirname(full), exist_ok=True)
    with open(full, 'w', encoding='utf-8', newline='\n') as f:
        f.write(content)
    print(f'  {path}')

w('.gitignore', 'venv/\n__pycache__/\n*.pyc\n.env\n*.db\n.vscode/\n.idea/\ndata/\n*.modflow\n')
w('.env.example', '# Bahr Environment\nDATABASE_URL=postgresql://bahr:bahr@localhost:5432/bahr\nMODFLOW_EXEC=/usr/local/bin/mf6\nSWAT_EXEC=/usr/local/bin/swat2012\n')
w('README.md', '# Bahr - Regional Water Budget Simulator\nPython/MODFLOW/SWAT+ scenario builder for the region.\n')
w('docker-compose.yml', '''version: "3.8"
services:
  api:
    build: ./src/api
    ports: ["8000:8000"]
    env_file: .env
  frontend:
    build: ./src/frontend
    ports: ["3000:3000"]
  postgres:
    image: postgis/postgis:15-3.4
    environment:
      POSTGRES_DB: bahr
      POSTGRES_USER: bahr
      POSTGRES_PASSWORD: bahr
    ports: ["5432:5432"]
    volumes: [pgdata:/var/lib/postgresql/data, ./data:/data]
volumes: {pgdata:}
''')

# FastAPI
w('src/api/Dockerfile', 'FROM python:3.11-slim\nWORKDIR /app\nRUN apt-get update && apt-get install -y libgdal-dev && rm -rf /var/lib/apt/lists/*\nCOPY requirements.txt .\nRUN pip install -r requirements.txt\nCOPY . .\nEXPOSE 8000\nCMD ["uvicorn", "main:app", "--host", "0.0.0.0"]\n')
w('src/api/requirements.txt', 'fastapi==0.109.0\nuvicorn==0.27.0\nsqlalchemy==2.0.25\npsycopg2-binary==2.9.9\ngeoalchemy2==0.14.0\npandas==2.1.0\nnumpy==1.26.0\nshapely==2.0.0\npydantic==2.5.0\n')
w('src/api/main.py', '''from fastapi import FastAPI
from routers import basins, scenarios, simulation, analytics

app = FastAPI(title="Bahr Water Budget API", version="0.1.0")
app.include_router(basins.router)
app.include_router(scenarios.router)
app.include_router(simulation.router)
app.include_router(analytics.router)
''')
w('src/api/models.py', '''from pydantic import BaseModel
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
''')
w('src/api/db.py', '''from sqlalchemy import create_engine
import os
DATABASE_URL = os.getenv("DATABASE_URL", "sqlite:///./bahr.db")
engine = create_engine(DATABASE_URL)
''')

w('src/api/routers/__init__.py', '')
w('src/api/routers/basins.py', '''from fastapi import APIRouter, HTTPException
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
''')
w('src/api/routers/scenarios.py', '''from fastapi import APIRouter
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
''')
w('src/api/routers/simulation.py', '''from fastapi import APIRouter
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
''')
w('src/api/routers/analytics.py', '''from fastapi import APIRouter
router = APIRouter(prefix="/api/analytics", tags=["analytics"])

@router.get("/water-budget/{basin_id}")
async def get_water_budget(basin_id: str):
    return {"basin_id": basin_id, "inflows": 2500000000, "outflows": 1800000000, "net": 700000000, "unit": "m3/year"}
''')

# Simulation Engine
w('src/simulator/water_budget.py', '''class WaterBudgetSimulator:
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
''')

# MODFLOW wrapper
w('src/models/modflow_wrapper.py', '''class ModflowWrapper:
    def __init__(self, executable="mf6"):
        self.executable = executable

    def build_model(self, name, nrow, ncol, delr, delc):
        return {"name": name, "grid": f"{nrow}x{ncol}", "status": "built"}

    def run(self, model_dir):
        return {"status": "completed", "model_dir": model_dir}
''')

# SWAT+ wrapper
w('src/models/swat_wrapper.py', '''class SwatPlusWrapper:
    def build_project(self, name, hrus=10):
        return {"name": name, "hrus": hrus, "status": "built"}

    def run_simulation(self, years=10):
        return {"status": "completed", "years": years}
''')

# React Frontend
w('src/frontend/package.json', json.dumps({
    "name": "bahr-frontend", "version": "0.1.0", "private": True,
    "scripts": {"dev": "next dev -p 3000", "build": "next build", "start": "next start"},
    "dependencies": {"next": "^14.1.0", "react": "^18.2.0", "react-dom": "^18.2.0", "recharts": "^2.10.0", "leaflet": "^1.9.0", "react-leaflet": "^4.0.0"}
}, indent=2))
w('src/frontend/Dockerfile', 'FROM node:20-alpine\nWORKDIR /app\nCOPY package.json ./\nRUN npm install\nCOPY . .\nRUN npm run build\nEXPOSE 3000\nCMD ["npm", "start"]\n')
w('src/frontend/next.config.js', '/** @type {import("next").NextConfig} */\nmodule.exports = { reactStrictMode: true };\n')
w('src/frontend/src/app/layout.js', 'export const metadata = { title: "Bahr - Water Budget Simulator" };\nexport default function RootLayout({ children }) { return <html lang="en"><body>{children}</body></html>; }\n')
w('src/frontend/src/app/page.js', '''
export default function BahrDashboard() {
  return <div className="min-h-screen bg-blue-50">
    <header className="bg-blue-800 text-white p-4 text-xl font-bold">Bahr - Water Budget Simulator</header>
    <main className="p-4 max-w-6xl mx-auto">
      <div className="grid grid-cols-3 gap-4 mb-6">
        {[["Jordan River Basin", "18,400 km2", "250 mm/yr"], ["Tigris-Euphrates", "879,000 km2", "200 mm/yr"], ["Nile Basin", "3,349,000 km2", "600 mm/yr"]].map(([n,a,p]) =>
          <div key={n} className="bg-white rounded-lg shadow p-4 hover:shadow-md cursor-pointer">
            <div className="font-semibold">{n}</div><div className="text-gray-500 text-sm">{a}</div><div className="text-blue-600 font-bold">{p}</div>
          </div>)}
      </div>
      <div className="grid grid-cols-2 gap-4">
        <div className="bg-white rounded-lg shadow p-4">
          <h3 className="font-semibold mb-2">Scenario Builder</h3>
          <div className="space-y-2">
            {["Climate Change (%)", "Population Growth (%)", "Irrigation Efficiency (%)"].map(label =>
              <div key={label}><label className="text-sm text-gray-600">{label}</label><input className="w-full border rounded p-2" type="number" /></div>)}
            <button className="bg-blue-600 text-white w-full p-2 rounded hover:bg-blue-700">Run Simulation</button>
          </div>
        </div>
        <div className="bg-white rounded-lg shadow p-4">
          <h3 className="font-semibold mb-2">Water Balance</h3>
          <div className="space-y-3">
            {[["Precipitation", "2,500 M m3"], ["Evapotranspiration", "1,800 M m3"], ["Runoff", "400 M m3"], ["Recharge", "300 M m3"]].map(([k,v],i) =>
              <div key={k} className="flex justify-between"><span>{k}</span><span className={"font-bold " + (i===0?"text-blue-600":"text-gray-600")}>{v}</span></div>)}
          </div>
        </div>
      </div>
    </main>
  </div>;
}''')

# Tests
w('tests/test_simulator.py', '''import sys; sys.path.insert(0, "src/simulator")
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
''')

print('Bahr project created!')
