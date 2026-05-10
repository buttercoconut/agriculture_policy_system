from fastapi import FastAPI
from .app.api import farmer, data_point, policy, farm

app = FastAPI(title="Agriculture Policy System API")

app.include_router(farmer.router, prefix="/farmer")
app.include_router(data_point.router, prefix="/data_point")
app.include_router(policy.router, prefix="/policy")
app.include_router(farm.router, prefix="/farm")
