import os
from dotenv import load_dotenv

load_dotenv()

BYBIT_API_KEY = os.getenv("BYBIT_API_KEY")
BYBIT_API_SECRET = os.getenv("BYBIT_API_SECRET")
BYBIT_BASE = os.getenv("BYBIT_BASE", "https://api-testnet.bybit.com")
WEBHOOK_SECRET = os.getenv("WEBHOOK_SECRET", "change_me")
