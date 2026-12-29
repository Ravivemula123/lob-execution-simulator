
from fastapi import FastAPI

from app.api.health import router as health_router

app = FastAPI(
    title="LOB Execution Simulator",
    description="Limit Order Book Microstructure and Optimal Execution Simulator",
    version="0.1.0",
)

app.include_router(health_router)


@app.get("/", tags=["Root"])
async def root():
    return {
        "message": "Welcome to LOB Execution Simulator"
    }
