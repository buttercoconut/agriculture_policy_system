# app/models/data_point.py
from pydantic import BaseModel, Field
from typing import Optional

class DataPointBase(BaseModel):
    farm_id: int = Field(..., example=1)
    metric: str = Field(..., example="yield_per_acre")
    value: float = Field(..., example=3.5)
    timestamp: str = Field(..., example="2024-03-15T10:00:00Z")

class DataPointCreate(DataPointBase):
    pass

class DataPointUpdate(BaseModel):
    value: Optional[float]
    timestamp: Optional[str]

class DataPoint(DataPointBase):
    id: int
    class Config:
        orm_mode = True
