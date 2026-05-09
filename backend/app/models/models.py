from sqlalchemy import Column, Integer, String, Date, ForeignKey, Float, DateTime
from sqlalchemy.orm import relationship
from sqlalchemy.ext.declarative import declarative_base

Base = declarative_base()

class Policy(Base):
    __tablename__ = "policies"
    policy_id = Column(Integer, primary_key=True, index=True)
    policy_name = Column(String, nullable=False)
    description = Column(String)
    start_date = Column(Date)
    end_date = Column(Date)
    target_farms = relationship("Farm", secondary="policy_farms", back_populates="policies")

class Farm(Base):
    __tablename__ = "farms"
    farm_id = Column(Integer, primary_key=True, index=True)
    farm_name = Column(String, nullable=False)
    location = Column(String)
    policies = relationship("Policy", secondary="policy_farms", back_populates="target_farms")
    farmers = relationship("Farmer", back_populates="farm")

class Farmer(Base):
    __tablename__ = "farmers"
    farmer_id = Column(Integer, primary_key=True, index=True)
    farmer_name = Column(String, nullable=False)
    farm_id = Column(Integer, ForeignKey("farms.farm_id"))
    farm = relationship("Farm", back_populates="farmers")

class DataPoint(Base):
    __tablename__ = "data_points"
    datapoint_id = Column(Integer, primary_key=True, index=True)
    policy_id = Column(Integer, ForeignKey("policies.policy_id"))
    farm_id = Column(Integer, ForeignKey("farms.farm_id"))
    farmer_id = Column(Integer, ForeignKey("farmers.farmer_id"))
    metric = Column(String)
    value = Column(Float)
    timestamp = Column(DateTime)

from sqlalchemy import Table
policy_farms = Table(
    "policy_farms",
    Base.metadata,
    Column("policy_id", Integer, ForeignKey("policies.policy_id")),
    Column("farm_id", Integer, ForeignKey("farms.farm_id")),
)

# Pydantic schemas
from pydantic import BaseModel
from datetime import date, datetime

class FarmBase(BaseModel):
    farm_name: str
    location: str | None = None

class FarmCreate(FarmBase):
    pass

class FarmRead(FarmBase):
    farm_id: int
    class Config:
        orm_mode = True

class PolicyBase(BaseModel):
    policy_name: str
    description: str | None = None
    start_date: date | None = None
    end_date: date | None = None

class PolicyCreate(PolicyBase):
    target_farms: list[int] | None = None

class PolicyRead(PolicyBase):
    policy_id: int
    target_farms: list[FarmRead] | None = None
    class Config:
        orm_mode = True

class DataPointBase(BaseModel):
    metric: str
    value: float
    timestamp: datetime | None = None

class DataPointCreate(DataPointBase):
    policy_id: int
    farm_id: int
    farmer_id: int

class DataPointRead(DataPointBase):
    datapoint_id: int
    class Config:
        orm_mode = True
