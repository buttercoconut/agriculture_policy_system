# API routers
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List

from ..models.models import Policy, Farm, Farmer, DataPoint, PolicyCreate, PolicyRead, FarmCreate, FarmRead, DataPointCreate, DataPointRead
from ..services.services import PolicySimulationService, PolicyAnalysisService, DataCollectionService
from ..config import get_db

router = APIRouter(prefix="/api", tags=["agriculture"])

# Dependency to get DB session

def get_db_session():
    db = get_db()
    try:
        yield db
    finally:
        db.close()

# Policy endpoints
@router.post("/policies", response_model=PolicyRead)
async def create_policy(policy: PolicyCreate, db: Session = Depends(get_db_session)):
    db_policy = Policy(**policy.dict(exclude={"target_farms"}))
    db.add(db_policy)
    db.commit()
    db.refresh(db_policy)
    # associate farms if provided
    if policy.target_farms:
        farms = db.query(Farm).filter(Farm.farm_id.in_(policy.target_farms)).all()
        db_policy.target_farms.extend(farms)
        db.commit()
    return db_policy

@router.get("/policies", response_model=List[PolicyRead])
async def read_policies(skip: int = 0, limit: int = 10, db: Session = Depends(get_db_session)):
    policies = db.query(Policy).offset(skip).limit(limit).all()
    return policies

# Farm endpoints
@router.post("/farms", response_model=FarmRead)
async def create_farm(farm: FarmCreate, db: Session = Depends(get_db_session)):
    db_farm = Farm(**farm.dict())
    db.add(db_farm)
    db.commit()
    db.refresh(db_farm)
    return db_farm

@router.get("/farms", response_model=List[FarmRead])
async def read_farms(skip: int = 0, limit: int = 10, db: Session = Depends(get_db_session)):
    farms = db.query(Farm).offset(skip).limit(limit).all()
    return farms

# Data point endpoints
@router.post("/data_points", response_model=DataPointRead)
async def create_data_point(dp: DataPointCreate, db: Session = Depends(get_db_session)):
    service = DataCollectionService(db)
    created = service.collect(**dp.dict())
    return created

@router.get("/data_points", response_model=List[DataPointRead])
async def read_data_points(skip: int = 0, limit: int = 10, db: Session = Depends(get_db_session)):
    dps = db.query(DataPoint).offset(skip).limit(limit).all()
    return dps

# Simulation endpoint
@router.post("/simulate", response_model=dict)
async def simulate(policy_id: int, db: Session = Depends(get_db_session)):
    dps = db.query(DataPoint).filter(DataPoint.policy_id == policy_id).all()
    data = [dp.__dict__ for dp in dps]
    service = PolicySimulationService(data)
    return service.run_simulation()

# Analysis endpoint
@router.post("/analyze", response_model=dict)
async def analyze(policy_id: int, db: Session = Depends(get_db_session)):
    dps = db.query(DataPoint).filter(DataPoint.policy_id == policy_id).all()
    data = [dp.__dict__ for dp in dps]
    service = PolicyAnalysisService(data)
    return service.analyze()
