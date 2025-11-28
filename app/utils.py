import logging


logger = logging.getLogger("geofence")
handler = logging.StreamHandler()
handler.setFormatter(
logging.Formatter("%(asctime)s %(levelname)s [%(name)s] %(message)s")
)
logger.addHandler(handler)
logger.setLevel(logging.INFO)