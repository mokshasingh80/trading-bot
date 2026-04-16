import os
from binance.client import Client as BinanceClient
from dotenv import load_dotenv

load_dotenv()

class Client(BinanceClient):
    def ping(self):
        return {"msg": "skipped"}  # disable ping

def get_client():
    client = Client(
        api_key=os.getenv("API_KEY"),
        api_secret=os.getenv("API_SECRET"),
    )

    # ONLY this line (important)
    client.FUTURES_URL = "https://demo-fapi.binance.com"

    return client


