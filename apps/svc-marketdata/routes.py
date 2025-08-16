from fastapi import APIRouter
import ccxt
R = APIRouter()
ex = ccxt.binance()

@R.get("/ticker/{symbol}")
def ticker(symbol: str):
    t = ex.fetch_ticker(symbol)
    return {"symbol": symbol, "last": t["last"]}

router = R
