#!/usr/bin/env python3
"""Buy one Bumble SMS from SMSPool.

The SMS must cost less than 20 cents. The number is written to a private file.
This script does not print the API key or the phone number.
"""

from __future__ import annotations

import argparse
import json
import os
import stat
import time
import urllib.parse
import urllib.request
from pathlib import Path

SERVICE = "142"
CAP_USD = 0.20
LIKELY_SUCCESS = 40
PURCHASE_WAIT = 30


def usd(value) -> float:
    price = float(value)
    if 1 <= price < 20:
        return price / 100.0
    return price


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


def cheap_countries(key: str) -> list[dict]:
    rows = post("/request/success_rate", {"key": key, "service": SERVICE})
    countries = post("/country/retrieve_all", {"key": key})
    region = {item.get("short_name"): item.get("region") for item in countries}
    ready = []
    for row in rows:
        stock = int(row.get("stock") or 0)
        success = int(row.get("success_rate") or 0)
        price = usd(row.get("low_price") or row.get("price") or 99)
        if stock <= 0 or success < LIKELY_SUCCESS or price >= CAP_USD:
            continue
        ready.append(
            {
                "code": row.get("short_name"),
                "name": row.get("name"),
                "price": price,
                "success": success,
                "region": region.get(row.get("short_name")),
            }
        )
    ready.sort(key=lambda item: (item["price"], 0 if item["region"] == "Europe" else 1, -item["success"]))
    return ready


def purchase(key: str, country: str) -> dict | None:
    result = post(
        "/purchase/sms",
        {"key": key, "country": country, "service": SERVICE, "pricing_option": "0"},
    )
    if not isinstance(result, dict) or result.get("success") != 1:
        return None
    cost = usd(result.get("cost") or 0)
    if cost >= CAP_USD:
        post("/sms/cancel", {"key": key, "orderid": result.get("order_id")})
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
    rates = cheap_countries(key)
    if not rates:
        print("No SMSPool number under 20 cents was available.", flush=True)
        raise SystemExit(2)
    deadline = time.time() + PURCHASE_WAIT
    first = rates[0]
    while time.time() < deadline:
        bought = purchase(key, first["code"])
        if bought:
            bought["country_name"] = first["name"]
            return bought
        time.sleep(3)
    for item in rates[1:5]:
        bought = purchase(key, item["code"])
        if bought:
            bought["country_name"] = item["name"]
            return bought
    print("No SMSPool number under 20 cents was available.", flush=True)
    raise SystemExit(2)


def main() -> None:
    parser = argparse.ArgumentParser(description="Buy one SMSPool number under 20 cents")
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
