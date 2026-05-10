# app/models/farmer.py
from pydantic import BaseModel, Field
from typing import Optional

class FarmerBase(BaseModel):
    name: str = Field(..., example="Kim Min-ji")
    age: int = Field(..., example=45)
    farm_id: int = Field(..., example=1)

class FarmerCreate(FarmerBase):
    pass

class FarmerUpdate(BaseModel):
    name: Optional[str]
    age: Optional[int]
    farm_id: Optional[int]

class Farmer(FarmerBase):
    id: int
    class Config:
        orm_mode = True
