from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from ccxt_client import get_client

R = APIRouter()

class ExecIn(BaseModel):
    symbol: str
    side: str  # BUY/SELL
    size_usdt: float

@R.post("/execute")
def execute(e: ExecIn):
    ex = get_client()
    ticker = ex.fetch_ticker(e.symbol)
    price = ticker[last]
    qty = round(e.size_usdt / price, 6)
    side = buy if e.side.upper()==BUY else sell
    try:
        order = ex.create_order(e.symbol, market, side, qty)
        return {"ok": True, "order": order}
    except Exception as err:
        raise HTTPException(status_code=400, detail=str(err))

router = R
