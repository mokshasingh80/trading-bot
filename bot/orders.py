import requests
import time
import hmac
import hashlib
import os
from urllib.parse import urlencode
from dotenv import load_dotenv

load_dotenv()

API_KEY = os.getenv("API_KEY")
API_SECRET = os.getenv("API_SECRET")

BASE_URL = "https://demo-fapi.binance.com"


def sign(params):
    query_string = urlencode(params)
    signature = hmac.new(
        API_SECRET.encode(), query_string.encode(), hashlib.sha256
    ).hexdigest()
    return signature


def place_market_order(symbol, side, quantity):
    endpoint = "/fapi/v1/order"

    params = {
        "symbol": symbol,
        "side": side,
        "type": "MARKET",
        "quantity": quantity,
        "timestamp": int(time.time() * 1000),
    }

    params["signature"] = sign(params)

    headers = {"X-MBX-APIKEY": API_KEY}

    response = requests.post(BASE_URL + endpoint, headers=headers, params=params)
    return response.json()


def place_limit_order(symbol, side, quantity, price):
    endpoint = "/fapi/v1/order"

    params = {
        "symbol": symbol,
        "side": side,
        "type": "LIMIT",
        "quantity": quantity,
        "price": price,
        "timeInForce": "GTC",
        "timestamp": int(time.time() * 1000),
    }

    params["signature"] = sign(params)

    headers = {"X-MBX-APIKEY": API_KEY}

    response = requests.post(BASE_URL + endpoint, headers=headers, params=params)
    return response.json()
