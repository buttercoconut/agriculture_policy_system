# services for policy simulation
import numpy as np
from typing import List
from datetime import datetime

# Dummy simulation: linear regression on data points
class PolicySimulationService:
    def __init__(self, data_points: List[dict]):
        self.data_points = data_points

    def run_simulation(self) -> dict:
        # Extract values and timestamps
        values = [dp["value"] for dp in self.data_points]
        times = [dp["timestamp"].timestamp() for dp in self.data_points]
        if len(values) < 2:
            return {"error": "Not enough data points for simulation"}
        # Simple linear regression
        coeffs = np.polyfit(times, values, 1)
        slope, intercept = coeffs
        return {
            "slope": slope,
            "intercept": intercept,
            "predicted_next": intercept + slope * datetime.now().timestamp(),
        }

# services for policy analysis
class PolicyAnalysisService:
    def __init__(self, data_points: List[dict]):
        self.data_points = data_points

    def analyze(self) -> dict:
        # Basic statistics
        values = [dp["value"] for dp in self.data_points]
        if not values:
            return {"error": "No data points"}
        return {
            "count": len(values),
            "mean": sum(values) / len(values),
            "min": min(values),
            "max": max(values),
        }

# services for data collection
class DataCollectionService:
    def __init__(self, db_session):
        self.db = db_session

    def collect(self, policy_id: int, farm_id: int, farmer_id: int, metric: str, value: float):
        from ..models.models import DataPoint
        from datetime import datetime
        dp = DataPoint(
            policy_id=policy_id,
            farm_id=farm_id,
            farmer_id=farmer_id,
            metric=metric,
            value=value,
            timestamp=datetime.utcnow(),
        )
        self.db.add(dp)
        self.db.commit()
        self.db.refresh(dp)
        return dp
