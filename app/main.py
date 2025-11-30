from fastapi import FastAPI, Request, Header, HTTPException
from pydantic import BaseModel
import hashlib, json
from loguru import logger
from cachetools import TTLCache
from .config import WEBHOOK_SECRET
from .bybit_client import place_order

app = FastAPI()
recent_alerts = TTLCache(maxsize=1024, ttl=10)

class AlertPayload(BaseModel):
    strategy: str | None
    signal: str | None
    side: str | None
    symbol: str
    time: str | None
    price: float | None
    custom: dict | None
    secret: str | None

def verify_webhook(body: bytes, header_sig: str | None) -> bool:
    if header_sig and header_sig == WEBHOOK_SECRET:
        return True
    try:
        data = json.loads(body)
        if data.get("secret") == WEBHOOK_SECRET:
            return True
    except Exception:
        pass
    return False

@app.post("/webhook")
async def webhook(request: Request, x_signature: str | None = Header(default=None)):
    body = await request.body()
    if not verify_webhook(body, x_signature):
        logger.warning("Webhook verification failed.")
        raise HTTPException(status_code=401, detail="Invalid webhook signature")
    try:
        payload = AlertPayload.parse_raw(body)
    except Exception as e:
        logger.error(f"Invalid payload: {e}")
        raise HTTPException(status_code=400, detail="Invalid JSON")
    alert_hash = hashlib.sha256(body).hexdigest()
    if alert_hash in recent_alerts:
        logger.info("Duplicate alert ignored")
        return {"status":"duplicate"}
    recent_alerts[alert_hash] = True
    qty = 1  # TODO: Risk management logic
    side = "Buy" if (payload.side and payload.side.upper().startswith("L")) else "Sell"
    result = await place_order(payload.symbol.replace(":",""), side, qty, order_type="Market")
    return {"status":"ok", "bybit": result}
