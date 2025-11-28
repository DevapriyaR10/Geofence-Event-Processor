from shapely.geometry import Point, Polygon


# Simple in-memory geofence definitions for the challenge.
# In production these would be stored in a spatial DB or config service.
GEOFENCES = {
"airport": Polygon([(12.950,77.660),(12.950,77.690),(12.930,77.690),(12.930,77.660)]),
"downtown": Polygon([(12.975,77.595),(12.975,77.615),(12.955,77.615),(12.955,77.595)]),
"stadium": Polygon([(12.980,77.640),(12.980,77.660),(12.970,77.660),(12.970,77.640)]),
}




def point_in_zone(lat: float, lon: float):
"""Return set of zone_ids that contain the point."""
pt = Point(lon, lat) # shapely Point uses (x=lon,y=lat)
zones = set()
for zid, poly in GEOFENCES.items():
# Use contains or covers to decide boundary semantics.
# We use 'covers' so points on boundary are considered inside.
if poly.covers(pt):
zones.add(zid)
return zones