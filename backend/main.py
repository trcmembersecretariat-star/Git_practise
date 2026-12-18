from pathlib import Path

from fastapi import FastAPI
from fastapi.responses import FileResponse

from backend.dispatch.router import router as dispatch_router
from backend.fleet.router import router as fleet_router
from backend.shipments.router import router as shipments_router

app = FastAPI(title="Logistics API")
FRONTEND_INDEX = Path(__file__).resolve().parent.parent / "frontend" / "index.html"


@app.get("/health")
def health():
    return {"status": "ok"}


@app.get("/", include_in_schema=False)
def dashboard():
    return FileResponse(FRONTEND_INDEX)


app.include_router(shipments_router)
app.include_router(fleet_router)
app.include_router(dispatch_router)
