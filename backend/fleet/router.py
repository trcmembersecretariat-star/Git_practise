from fastapi import APIRouter

router = APIRouter(prefix="/api/fleet", tags=["fleet"])
_VEHICLES = [
    {"id": "TRK-101", "driver": "Bikram", "capacity_kg": 12000, "status": "IDLE"},
]

@router.get("")
def list_vehicles():
    return {"items": _VEHICLES}

@router.post("", status_code=201)
def register_vehicle(payload: dict):
    record = {"id": f"TRK-{102 + len(_VEHICLES)}", "status": "IDLE", **payload}
    _VEHICLES.append(record)
    return record
