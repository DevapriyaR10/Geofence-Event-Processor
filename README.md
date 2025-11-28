# Geofence Event Processor (FastAPI + Shapely)

## Overview
This small service accepts vehicle location events, computes which configured geofences contain the point, detects enter/exit transitions for each vehicle, and returns geofence events. It's intended as a concise, deployable demo showing practical engineering decisions.


## Features implemented
- POST /event to submit `vehicle_id`, `lat`, `lon`, `timestamp`
- GET /vehicle/{vehicle_id}/zones to query current known zones for a vehicle
- GET /zones to list defined polygon coordinates
- In-memory store with change detection (replaceable with Redis)
- Polygons defined using Shapely
- Basic logging and structured event response


## Tradeoffs & assumptions
- We use an in-memory store for simplicity. This is not safe across processes or restarts.
- Polygons are defined in code for the exercise; in production they'd come from a DB or admin UI.
- Time is treated as opaque strings from client. For strong ordering or dedup, use timestamps and compare.
- No authentication implemented; should add API keys or mTLS in prod.
- Boundary semantics: `covers` is used so points on the boundary are considered inside.


## Run locally (recommended)
1. Create a virtualenv: `python -m venv .venv && source .venv/bin/activate`
2. Install: `pip install -r requirements.txt`
3. Run: `uvicorn app.main:app --reload --port 8000`
4. Open http://localhost:8000/docs for interactive API docs


## Docker
docker build -t geofence-service:local . docker run -p 8000:8000 geofence-service:local
or with docker-compose: `docker-compose up --build`


## Example usage
Send an event with curl:
curl -X POST http://localhost:8000/event
-H "Content-Type: application/json"
-d '{"vehicle_id":"veh-123","lat":12.965,"lon":77.605,"timestamp":"2025-11-27T14:00:00Z"}'
Query current zones:
curl http://localhost:8000/vehicle/veh-123/zones
List zone polygons:
curl http://localhost:8000/zones

## Operational considerations
- Persist state in Redis with TTL for expiry and to share across processes.
- Use a message queue (Kafka / PubSub) to publish enter/exit events and let downstream systems (billing, notifications) consume them.
- Add metrics (Prometheus): counters for events received, geofence enters/exits, processing latency.
- Add structured logs and correlation IDs to trace per-vehicle workflows.
- Rate limiting and authentication.
- Use spatial index (R-tree, PostGIS) for many geofences.


## Edge cases handled / notes
- Points on boundaries are `inside` via `covers`.
- If two consecutive location updates are received with the same zone set, no events are emitted.
- If events arrive out-of-order, store-level logic should compare timestamps to avoid regressions. Currently not implemented to keep example concise.


## What I'd improve with more time
- Replace in-memory store with Redis (hashes + sets) and use stream processing for durability.
- Support polygon updates at runtime (admin API).
- Add authentication, rate-limiting, and input validation extension (e.g., lat/lon ranges).
- Add end-to-end tests and CI pipeline.
- Add per-vehicle state TTL and cleanup garbage collection.
- Add circuit-breaker and backpressure handling when publishing downstream.
- Support more complex geofence shapes and multi-ring polygons.