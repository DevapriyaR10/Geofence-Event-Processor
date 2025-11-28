from app.geofences import GEOFENCES, point_in_zone




def test_point_inside_outside():
# pick a point inside the downtown polygon from our definitions
# downtown approx lat 12.965, lon 77.605 (note: these values come from our sample polygons)
inside = point_in_zone(12.965, 77.605)
assert isinstance(inside, set)


# point far away should return empty
outside = point_in_zone(0.0, 0.0)
assert outside == set()