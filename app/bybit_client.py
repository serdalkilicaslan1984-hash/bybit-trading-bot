import time, hmac, hashlib, json
import httpx
from loguru import logger
from .config import BYBIT_API_KEY, BYBIT_API_SECRET, BYBIT_BASE

def bybit_sign(origin: str, secret: str):
    return hmac.new(secret.encode(), origin.encode(), hashlib.sha256).hexdigest()

async def place_order(symbol: str, side: str, qty: float, order_type="Market", price: float=None):
    url = f"{BYBIT_BASE}/v5/order/create"
    timestamp = str(int(time.time() * 1000))
    body = {
        "category": "linear",
        "symbol": symbol,
        "side": side,
        "orderType": order_type,
        "qty": str(qty),
        "timeInForce": "GTC"
    }
    if price and order_type.lower() == "limit":
        body["price"] = str(price)
    body_json = json.dumps(body, separators=(',',':'))
    recv_window = "5000"
    origin = f"accessKey={BYBIT_API_KEY}&body={body_json}&timestamp={timestamp}&recvWindow={recv_window}"
    signature = bybit_sign(origin, BYBIT_API_SECRET)
    headers = {
        "Content-Type":"application/json",
        "X-BAPI-API-KEY": BYBIT_API_KEY,
        "X-BAPI-TIMESTAMP": timestamp,
        "X-BAPI-SIGN": signature,
        "X-BAPI-RECV-WINDOW": recv_window
    }
    async with httpx.AsyncClient(timeout=10) as client:
        resp = await client.post(url, headers=headers, json=body)
        logger.info(f"Bybit response status {resp.status_code} body {resp.text}")
        return resp.json()
