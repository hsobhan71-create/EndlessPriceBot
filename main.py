
import os
import time
import requests
from datetime import datetime
from zoneinfo import ZoneInfo

TOKEN = os.environ["BOT_TOKEN"]
CHANNEL = "@Endlesstonprice"

def get_prices():
    ton_response = requests.get(
        "https://api.coingecko.com/api/v3/simple/price",
        params={
            "ids": "the-open-network,tether",
            "vs_currencies": "usd"
        },
        timeout=30
    )

    ton_response.raise_for_status()
    data = ton_response.json()

    ton_usd = float(data["the-open-network"]["usd"])
    usdt_usd = float(data["tether"]["usd"])

    response = requests.get(
        "https://api.wallex.ir/v1/depth",
        params={"symbol": "USDTTMN"},
        timeout=30
    )

    response.raise_for_status()
    exchange = response.json()

    usdt_toman = float(
        exchange["result"]["bid"][0]["price"]
    )

    ton_toman = ton_usd * usdt_toman

    return ton_usd, ton_toman, usdt_usd, usdt_toman


def send_message(message):
    url = f"https://api.telegram.org/bot{TOKEN}/sendMessage"

    response = requests.post(
        url,
        data={
            "chat_id": CHANNEL,
            "text": message
        },
        timeout=30
    )

    response.raise_for_status()

    result = response.json()

    if not result.get("ok"):
        raise RuntimeError("Telegram message failed")


def main():
    ton_usd, ton_toman, usdt_usd, usdt_toman = get_prices()

    now = datetime.now(
        ZoneInfo("Asia/Tehran")
    ).strftime("%Y-%m-%d %H:%M")

    messages = [
        f"TON / USD\n${ton_usd:,.4f}\n{now}",
        f"TON / TOMAN\n{ton_toman:,.0f} تومان\n{now}",
        f"USDT / USD\n${usdt_usd:,.4f}\n{now}",
        f"USDT / TOMAN\n{usdt_toman:,.0f} تومان\n{now}"
    ]

    for message in messages:
        send_message(message)
        time.sleep(1)


if __name__ == "__main__":
    main()
