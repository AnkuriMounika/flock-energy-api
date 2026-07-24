from fastapi import FastAPI
from app.client import UrjaPortalClient

app = FastAPI(
    title="Flock Energy API",
    description="REST API Wrapper for Urja Meter Ops",
    version="1.0.0"
)

portal = UrjaPortalClient()


@app.get("/")
def home():
    return {
        "message": "Welcome to Flock Energy API"
    }


@app.get("/api/v1/meters")
def get_meters():

    data = portal.get_meters()

    return {
        "success": True,
        "count": len(data["data"]),
        "total": data["total"],
        "page": data["page"],
        "meters": data["data"]
    }


@app.get("/api/v1/meters/{meter_id}")
def get_meter_details(meter_id: str):

    # Get meter list
    meters = portal.get_meters()["data"]

    meter = None

    for m in meters:
        if m["meterId"] == meter_id:
            meter = m
            break

    if meter is None:
        return {
            "success": False,
            "message": "Meter not found"
        }

    geo = portal.get_meter_geo(meter_id)
    energy = portal.get_meter_energy(meter_id)

    return {
        "success": True,
        "meter": meter,
        "location": geo["data"],
        "energy": energy["data"]
    }