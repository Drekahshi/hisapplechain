from fastapi import FastAPI
from .api.endpoints import router as api_router

app = FastAPI(title="HISA People Chain (HPC) Agentic Ecosystem")

app.include_router(api_router, prefix="/api/v1")

@app.get("/")
async def root():
    return {"message": "Welcome to the HISA People Chain (HPC) Agentic Ecosystem"}
