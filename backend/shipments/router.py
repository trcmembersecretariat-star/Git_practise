from fastapi import APIRouter

router = APIRouter(prefix="/api/shipments", tags=["shipments"])
_SHIPMENTS = [{"id": "SHP-1001", "status": "CREATED", "origin": "KTM", "dest": "PKR"}]

@router.get("")
def list_shipments():
    return {"items": _SHIPMENTS}

@router.post("", status_code=201)
def create_shipment(payload: dict):
    record = {"id": f"SHP-{1002 + len(_SHIPMENTS)}", "status": "CREATED", **payload}
    _SHIPMENTS.append(record)
    return record
