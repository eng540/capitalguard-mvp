from fastapi import Header, HTTPException
import os
JWT_SECRET = os.getenv("JWT_SECRET", "change_me")
# تبسيط: قبول أي Authorization Bearer غير فارغ كـ MVP
async def auth(authorization: str | None = Header(default=None)):
    if not authorization:
        raise HTTPException(status_code=401, detail="Unauthorized")
    return {"sub": "demo-user"}
