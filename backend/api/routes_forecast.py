from fastapi import APIRouter

router = APIRouter(prefix="/forecast", tags=["Forecast Engine"])

router = APIRouter(prefix="/forecast", tags=["Forecast Engine"])

@router.get("/")
def forecast():
    return {"message": "Forecast engine coming next"}
