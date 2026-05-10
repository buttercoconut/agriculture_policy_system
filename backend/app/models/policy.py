# app/models/policy.py
from pydantic import BaseModel, Field
from typing import Optional

class PolicyBase(BaseModel):
    name: str = Field(..., example="Subsidy for Organic Farming")
    description: Optional[str] = Field(None, example="Provides subsidies to organic farms")
    effective_date: str = Field(..., example="2024-01-01")
    expiration_date: Optional[str] = Field(None, example="2025-12-31")

class PolicyCreate(PolicyBase):
    pass

class PolicyUpdate(BaseModel):
    name: Optional[str]
    description: Optional[str]
    effective_date: Optional[str]
    expiration_date: Optional[str]

class Policy(PolicyBase):
    id: int

    class Config:
        orm_mode = True
