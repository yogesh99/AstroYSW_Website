from fastapi import FastAPI
from app.routers import health

app = FastAPI(title="Astroysw API", version="v1")

app.include_router(health.router, prefix="/health")

@app.get("/")
def root():
    return {"status": "ok"}
