from fastapi import FastAPI
from routes.import_routes import router as import_router
from routes.job_routes import router as job_router

app = FastAPI(title="Import API Service")

app.include_router(import_router)
app.include_router(job_router)

@app.get("/health")
def health():
    return {"status": "ok"}
