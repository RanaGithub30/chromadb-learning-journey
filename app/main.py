from fastapi import FastAPI, HTTPException
from app.routers import vehicle_router, filter_router

app = FastAPI(
    title="Vehicle Management API",
    description="REST API for managing and searching vehicle vectors",
    version="1.0.0"
)

# HOME
@app.get("/")
def home():

    return {
        "message": "Vehicle Vector Database API is running"
    }

# Include Routers
app.include_router(vehicle_router.router)
app.include_router(filter_router.router)    