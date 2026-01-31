from fastapi import APIRouter

router = APIRouter(prefix="/simulation", tags=["Simulation Engine"])

@router.get("/")
def simulation():
    return {"message": "Simulation engine coming next"}
