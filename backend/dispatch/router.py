from fastapi import APIRouter

router = APIRouter(prefix="/api/dispatch", tags=["dispatch"])
_DISPATCHES = [
    {
        "dispatch_id": "DSP-1",
        "shipment_id": "SHP-1001",
        "vehicle_id": "TRK-101",
        "eta_hours": 6.5,
        "status": "ASSIGNED",
    }
]


@router.get("")
def list_dispatches():
    return {"items": _DISPATCHES}


@router.post("", status_code=201)
def create_dispatch(payload: dict):
    record = {
        "dispatch_id": f"DSP-{len(_DISPATCHES) + 1}",
        "status": "ASSIGNED",
        **payload,
    }
    _DISPATCHES.append(record)
    return record
