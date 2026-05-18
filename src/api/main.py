from fastapi import FastAPI
from routers import basins, scenarios, simulation, analytics

app = FastAPI(title="Bahr Water Budget API", version="0.1.0")
app.include_router(basins.router)
app.include_router(scenarios.router)
app.include_router(simulation.router)
app.include_router(analytics.router)
