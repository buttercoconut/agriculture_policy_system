# app/models/farm.py
from pydantic import BaseModel, Field
from typing import Optional

class FarmBase(BaseModel):
    name: str = Field(..., example="Green Valley Farm")
    location: str = Field(..., example="Seoul")
    size_acres: float = Field(..., example=50.0)

class FarmCreate(FarmBase):
    pass

class FarmUpdate(BaseModel):
    name: Optional[str]
    location: Optional[str]
    size_acres: Optional[float]

class Farm(FarmBase):
    id: int
    class Config:
        orm_mode = True
