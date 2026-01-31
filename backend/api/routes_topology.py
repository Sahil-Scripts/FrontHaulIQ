from fastapi import APIRouter
from engines.topology_engine import run_topology_pipeline

router = APIRouter(prefix="/topology", tags=["Topology Engine"])

@router.get("/")
def topology():
    result = run_topology_pipeline()
    return result
