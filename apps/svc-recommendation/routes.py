from fastapi import APIRouter
from pydantic import BaseModel
from db import q
from bus import publish

R = APIRouter()

class RecIn(BaseModel):
    symbol: str
    side: str
    entry: float
    tp: float
    sl: float
    note: str | None = None

@R.post("/recommendations")
def create_rec(rec: RecIn):
    row = q(
        """
        INSERT INTO recommendations (author_id, symbol, side, entry, tp, sl, note)
        VALUES ((SELECT id FROM users WHERE role=ANALYST LIMIT 1), %s,%s,%s,%s,%s,%s)
        RETURNING id, symbol, side, entry, tp, sl, status, published_at
        """,
        (rec.symbol, rec.side, rec.entry, rec.tp, rec.sl, rec.note)
    )
    data = row[0]
    publish("recommendation.created", {
        "id": str(data[0]), "symbol": data[1], "side": data[2],
        "entry": float(data[3]), "tp": float(data[4]), "sl": float(data[5])
    })
    return {"ok": True, "data": {
        "id": str(data[0]), "symbol": data[1], "side": data[2],
        "entry": float(data[3]), "tp": float(data[4]), "sl": float(data[5]),
        "status": data[6]
    }}

router = R
