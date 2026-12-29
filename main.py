import os
import requests

TOKEN = os.environ["BOT_TOKEN"]
CHANNEL = "@Endlesstonprice"

def main():
    ton = requests.get(
        "https://api.coingecko.com/api/v3/simple/price",
        params={
            "ids": "the-open-network",
            "vs_currencies": "usd"
        },
        timeout=30
    )
    ton.raise_for_status()
    ton_usd = ton.json()["the-open-network"]["usd"]

    exchange = requests.get(
        "https://api.wallex.ir/v1/depth",
        params={"symbol": "USDTTMN"},
        timeout=30
    )
    exchange.raise_for_status()

    usdt_toman = float(
        exchange.json()["result"]["bid"][0]["price"]
    )

    price = round(ton_usd * usdt_toman)

    response = requests.post(
        f"https://api.telegram.org/bot{TOKEN}/sendMessage",
        data={
            "chat_id": CHANNEL,
            "text": f"{price:,} T"
        },
        timeout=30
    )
    response.raise_for_status()

if __name__ == "__main__":
    main()
