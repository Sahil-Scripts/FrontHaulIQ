from fastapi import FastAPI
from api import routes_topology, routes_capacity, routes_forecast, routes_simulation
from fastapi.responses import HTMLResponse


app = FastAPI(
    title="FronthaulIQ - Telecom Intelligence Engine",
    description="Predictive, Graph-Driven, Cost-Aware Fronthaul Optimization System",
    version="1.0"
)

app.include_router(routes_topology.router)
app.include_router(routes_capacity.router)
app.include_router(routes_forecast.router)
app.include_router(routes_simulation.router)

@app.get("/")
def root():
    return {"status": "FronthaulIQ Backend Running"}

@app.get("/dashboard", response_class=HTMLResponse)
def dashboard():
    with open("dashboard.html", "r", encoding="utf-8") as f:
        return f.read()

