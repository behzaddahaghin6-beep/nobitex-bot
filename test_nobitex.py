import os
import requests
import time
import hmac
import hashlib

API_KEY = os.environ.get("NOBITEX_API_KEY")

BASE_URL = "https://api.nobitex.ir"

def get_wallets():
    path = "/users/wallets/list"
    url = BASE_URL + path

    nonce = str(int(time.time() * 1000))
    message = nonce + path
    signature = hmac.new(
        API_KEY.encode(),
        message.encode(),
        hashlib.sha256
    ).hexdigest()

    headers = {
        "Authorization": f"Token {API_KEY}",
        "X-Nonce": nonce,
        "X-Signature": signature
    }

    r = requests.get(url, headers=headers)
    print(r.status_code)
    print(r.text)

get_wallets()
