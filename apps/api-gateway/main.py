from fastapi import FastAPI
from routes import router
app = FastAPI(title="CapitalGuard Gateway")
app.include_router(router, prefix="/api")
