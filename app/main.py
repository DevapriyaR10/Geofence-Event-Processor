from fastapi import FastAPI, HTTPException
from app.models import LocationEvent, GeofenceEvent, ZoneStatus
from app.geofences import point_in_zone, GEOFENCES
from app.storage import store
from app.utils import logger
from typing import Dict


app = FastAPI(title="Geofence Event Processor", version="0.1")




@app.post("/event", status_code=200)
async def receive_event(event: LocationEvent):
"""
Accepts location events and returns any generated geofence enter/exit events.
"""
try:
zones_now = point_in_zone(event.lat, event.lon)
except Exception as e:
logger.exception("Failed to evaluate geofence")
raise HTTPException(status_code=500, detail="Geofence evaluation error")


entered, exited = store.update_and_detect(event.vehicle_id, zones_now)


ge_events = []
for z in entered:
ge = GeofenceEvent(vehicle_id=event.vehicle_id, zone_id=z, event="enter", lat=event.lat, lon=event.lon, timestamp=event.timestamp)
ge_events.append(ge.dict())
logger.info(f"VE:{event.vehicle_id} ENTER {z}")


for z in exited:
ge = GeofenceEvent(vehicle_id=event.vehicle_id, zone_id=z, event="exit", lat=event.lat, lon=event.lon, timestamp=event.timestamp)
ge_events.append(ge.dict())
logger.info(f"VE:{event.vehicle_id} EXIT {z}")


# In production: publish to Kafka / webhook / notification pipeline
return {"events": ge_events}




@app.get("/vehicle/{vehicle_id}/zones", response_model=ZoneStatus)
async def query_vehicle_zones(vehicle_id: str):
current = store.get_zones(vehicle_id)
return ZoneStatus(vehicle_id=vehicle_id, current_zones={z: True for z in sorted(list(current))})




@app.get("/zones")
async def list_zones():
# helpful for UI to get zone polygons (simple bbox here)
zones = {}
for zid, poly in GEOFENCES.items():
coords = list(poly.exterior.coords)
zones[zid] = coords
return {"zones": zones}