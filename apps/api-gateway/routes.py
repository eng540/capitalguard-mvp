import os, httpx
from fastapi import APIRouter, Depends
from security import auth

R = APIRouter()
REC = os.getenv("RECOMMENDATION_URL")
EXE = os.getenv("EXECUTION_URL")

@R.get("/health")
async def health():
    return {"ok": True}

@R.post("/recommendations")
async def create_rec(body: dict, user=Depends(auth)):
    async with httpx.AsyncClient() as c:
        r = await c.post(f"{REC}/v1/recommendations", json=body)
    return r.json()

@R.post("/execute")
async def execute(body: dict, user=Depends(auth)):
    async with httpx.AsyncClient() as c:
        r = await c.post(f"{EXE}/v1/execute", json=body)
    return r.json()

router = R
