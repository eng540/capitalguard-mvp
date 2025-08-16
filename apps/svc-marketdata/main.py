from fastapi import FastAPI
from routes import router
app = FastAPI(title="MarketData Service")
app.include_router(router, prefix="/v1")
