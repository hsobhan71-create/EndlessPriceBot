
import os
import time
import requests
from datetime import datetime

TOKEN = os.environ["BOT_TOKEN"]
CHANNEL = "@Endlesstonprice"

def send_message(text):
    url = f"https://api.telegram.org/bot{TOKEN}/sendMessage"
    requests.post(url, data={
        "chat_id": CHANNEL,
        "text": text
    }, timeout=20)

def get_prices():
    ton_data = requests.get(
        "https://api.coingecko.com/api/v3/simple/price",
        params={"ids": "the-open-network", "vs_currencies": "usd"},
        timeout=20
    ).json()

    ton_usd = ton_data["the-open-network"]["usd"]

    response = requests.get(
    "https://apiv2.nobitex.ir/v3/orderbook/USDTIRT",
    headers={"User-Agent": "Mozilla/5.0"},
    timeout=20
)

response.raise_for_status()
exchange = response.json()

    usdt_toman = float(exchange["bids"][0][0]) / 10
    ton_toman = ton_usd * usdt_toman

    return ton_usd, ton_toman, usdt_toman

def main():
    ton_usd, ton_toman, usdt_toman = get_prices()
    now = datetime.now().strftime("%Y-%m-%d %H:%M")

    messages = [
        f"TON / USD\n${ton_usd:,.4f}\n{now}",
        f"TON / TOMAN\n{ton_toman:,.0f} تومان\n{now}",
        f"USDT / USD\n$1.00 (تقریبی)\n{now}",
        f"USDT / TOMAN\n{usdt_toman:,.0f} تومان\n{now}"
    ]

    for message in messages:
        send_message(message)
        time.sleep(1)

if __name__ == "__main__":
    main()
