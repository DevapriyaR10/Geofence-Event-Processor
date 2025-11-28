from pydantic import BaseModel, Field
from typing import Dict, Any


class LocationEvent(BaseModel):
vehicle_id: str = Field(..., description="Unique vehicle identifier")
lat: float
lon: float
timestamp: str = Field(None, description="ISO8601 timestamp (optional)")


class ZoneStatus(BaseModel):
vehicle_id: str
current_zones: Dict[str, Any]


class GeofenceEvent(BaseModel):
vehicle_id: str
zone_id: str
event: str # 'enter' or 'exit'
lat: float
lon: float
timestamp: str = None