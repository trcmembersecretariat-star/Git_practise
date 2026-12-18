from fastapi import FastAPI

from backend.shipments.router import router as shipments_router

app = FastAPI(title="Logistics API")

@app.get("/health")
def health():
    return {"status": "ok"}

app.include_router(shipments_router)
