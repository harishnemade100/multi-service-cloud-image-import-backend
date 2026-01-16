from fastapi import FastAPI
from app.routes.import_routes import router as import_router
from app.routes.job_routes import router as job_router

app = FastAPI(title="API Service")

app.include_router(import_router)
app.include_router(job_router)

@app.get("/health")
def health():
    return {"status": "ok"}
