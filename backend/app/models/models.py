from pydantic import BaseModel, Field
from datetime import date
from typing import List

class Farm(BaseModel):
    farm_id: int = Field(..., alias='farm_id')
    farm_name: str
    location: str
    area_hectares: float

class Farmer(BaseModel):
    farmer_id: int
    name: str
    farm_id: int

class Policy(BaseModel):
    policy_id: int
    policy_name: str
    description: str
    start_date: date
    end_date: date
    target_farms: List[Farm] = []

class DataPoint(BaseModel):
    datapoint_id: int
    policy_id: int
    farm_id: int
    farmer_id: int
    metric: str
    value: float
    recorded_at: date
