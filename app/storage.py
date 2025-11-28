"""
Simple in-memory storage with an interface that can be replaced by Redis / DB.
Stores current vehicle -> set(zones) mapping and exposes change detection logic.


Not thread-safe for multi-process; in production use Redis or another external store.
"""
from typing import Dict, Set


class InMemoryStore:
def __init__(self):
# vehicle_id -> set(zone_id)
self._vehicle_zones: Dict[str, Set[str]] = {}


def get_zones(self, vehicle_id: str):
return set(self._vehicle_zones.get(vehicle_id, set()))


def set_zones(self, vehicle_id: str, zones: Set[str]):
self._vehicle_zones[vehicle_id] = set(zones)


def update_and_detect(self, vehicle_id: str, new_zones: Set[str]):
"""
Returns two lists: (entered_zones, exited_zones)
and updates the stored value.
"""
old = self.get_zones(vehicle_id)
entered = sorted(list(new_zones - old))
exited = sorted(list(old - new_zones))
self.set_zones(vehicle_id, new_zones)
return entered, exited


# Single global store used by the demo
store = InMemoryStore()