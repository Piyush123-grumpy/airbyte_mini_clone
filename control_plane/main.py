from fastapi import FastAPI

from ingestion_control.api.routes.connectors import router as connectors_router

app = FastAPI()

app.include_router(connectors_router)


@app.get("/")
def hello():
    return {"message": "Hello from Control Plane"}
