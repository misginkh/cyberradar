from fastapi import APIRouter

router = APIRouter()

@router.get("/")
def root():
    return {
        "message": "Welcome to CyberRadar!",
        "status": "online",
        "version": "0.1.0"
    }
