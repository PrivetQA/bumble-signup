#!/usr/bin/env python3
"""Buy one Bumble SMS from SMSPool.

Latvia is bought when it is under $0.20 and at least 70% of its SMS arrive.
Otherwise another country under $0.20 is used, and 70% comes before a weaker rate.
When that band has no number, the same order is used under $0.30.
The number is written to a private file. This script does not print the API key
or the phone number.
"""

from __future__ import annotations

import argparse
import json
import os
import stat
import time
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path

SERVICE = "142"
PURCHASE_WAIT = 30

CAP_USD = 0.20
FALLBACK_CAP_USD = 0.30
PREFERRED_SUCCESS = 70


def usd(value) -> float:
    price = float(value)
    if 1 <= price < 20:
        return price / 100.0
    return price


def _latvia(row: dict) -> bool:
    return row.get("code") == "LV" or str(row.get("name") or "").lower() == "latvia"


def rank_offers(rows: list[dict], cap: float = CAP_USD) -> list[dict]:
    ready = [
        row
        for row in rows
        if int(row.get("stock") or 0) > 0 and float(row.get("price") or 99) < cap
    ]

    def key(row: dict):
        strong = int(row.get("success") or 0) >= PREFERRED_SUCCESS
        return (
            0 if strong else 1,
            0 if _latvia(row) else 1,
            0 if row.get("region") == "Europe" else 1,
            -int(row.get("success") or 0),
            float(row.get("price") or 99),
            str(row.get("name") or ""),
        )

    return sorted(ready, key=key)


def price_bands(rows: list[dict]) -> tuple[list[dict], list[dict]]:
    cheap = rank_offers(rows, CAP_USD)
    wider = [
        row
        for row in rank_offers(rows, FALLBACK_CAP_USD)
        if float(row.get("price") or 99) >= CAP_USD
    ]
    return cheap, wider



def load_key(path: str) -> str:
    env = os.environ.get("SMSPOOL_API_KEY", "").strip()
    if env:
        return env
    file = Path(path) if path else None
    if file and file.is_file():
        data = json.loads(file.read_text())
        found = str(data.get("smspool_api_key") or "").strip()
        if found:
            return found
    print("Ask the person for the SMSPool API key. It is not on this machine.", flush=True)
    raise SystemExit(2)


def post(path: str, data: dict):
    body = urllib.parse.urlencode(data).encode()
    request = urllib.request.Request("https://api.smspool.net" + path, data=body)
    with urllib.request.urlopen(request, timeout=30) as response:
        return json.loads(response.read())


def listed_offers(key: str) -> list[dict]:
    rows = post("/request/success_rate", {"key": key, "service": SERVICE})
    countries = post("/country/retrieve_all", {"key": key})
    region = {item.get("short_name"): item.get("region") for item in countries}
    ready = []
    for row in rows:
        stock = int(row.get("stock") or 0)
        success = int(row.get("success_rate") or 0)
        price = usd(row.get("price") or row.get("low_price") or 99)
        ready.append(
            {
                "code": row.get("short_name"),
                "name": row.get("name"),
                "price": price,
                "success": success,
                "stock": stock,
                "region": region.get(row.get("short_name")),
            }
        )
    return ready


def cheap_countries(key: str) -> list[dict]:
    return rank_offers(listed_offers(key))


def purchase(key: str, country: str, max_price: str = "0.19", cap: float = CAP_USD) -> dict | None:
    try:
        result = post(
            "/purchase/sms",
            {
                "key": key,
                "country": country,
                "service": SERVICE,
                "pricing_option": "1",
                "max_price": max_price,
            },
        )
    except urllib.error.HTTPError:
        return None
    if not isinstance(result, dict) or result.get("success") != 1:
        return None
    cost = usd(result.get("cost") or 0)
    if cost >= cap:
        order_id = result.get("order_id")
        for _ in range(4):
            try:
                post("/sms/cancel", {"key": key, "orderid": order_id})
                break
            except Exception:
                time.sleep(8)
        return None
    return {
        "order_id": result.get("order_id"),
        "number": str(result.get("number")),
        "national": str(result.get("phonenumber")),
        "calling_code": str(result.get("cc")),
        "country": country,
        "cost": cost,
    }


def buy(key: str) -> dict:
    cheap, wider = price_bands(listed_offers(key))
    bands = (
        (CAP_USD, "0.19", cheap),
        (FALLBACK_CAP_USD, "0.29", wider),
    )
    for cap, max_price, band in bands:
        for item in band:
            bought = purchase(key, item["code"], max_price, cap)
            if bought:
                bought["country_name"] = item["name"]
                return bought
    print("No SMSPool number under 30 cents was available.", flush=True)
    raise SystemExit(2)


def main() -> None:
    parser = argparse.ArgumentParser(description="Buy one SMSPool number, under 20 cents or else under 30")
    parser.add_argument("--key-file", default="", help="JSON file with smspool_api_key")
    parser.add_argument("--out", default="/tmp/bumble-number.json", help="private file for the number")
    args = parser.parse_args()
    key = load_key(args.key_file)
    bought = buy(key)
    out = Path(args.out)
    out.write_text(json.dumps(bought))
    os.chmod(out, stat.S_IRUSR | stat.S_IWUSR)
    print(
        json.dumps(
            {
                "country": bought.get("country_name"),
                "cost": bought.get("cost"),
                "saved": str(out),
            }
        ),
        flush=True,
    )


if __name__ == "__main__":
    main()
