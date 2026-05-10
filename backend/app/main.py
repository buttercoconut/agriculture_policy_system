# app/main.py
from fastapi import FastAPI
from .api import policy, farm, farmer, data_point
from config import settings

app = FastAPI(title=settings.APP_NAME, version=settings.APP_VERSION)

app.include_router(policy.router, prefix="/policy", tags=["policy"])
app.include_router(farm.router, prefix="/farm", tags=["farm"])
app.include_router(farmer.router, prefix="/farmer", tags=["farmer"])
app.include_router(data_point.router, prefix="/data_point", tags=["data_point"])

@app.get("/")
async def root():
    return {"message": "Welcome to the Agriculture Policy Simulation API"}
