#!/usr/bin/env python3
"""Zero-dependency hotel & Airbnb search example using the RouteAnyDay REST API.

Usage:
    python3 examples/search_hotels.py "Barcelona" 2027-03-10 2027-03-14 [hotel|airbnb|vacation_rental]
"""

import json
import os
import sys
import urllib.request

API_URL = "https://routeanyday.com/v1/hotels/search"


def main() -> None:
    if len(sys.argv) < 4:
        print('Usage: python3 examples/search_hotels.py "CITY" CHECK_IN CHECK_OUT [hotel|airbnb|vacation_rental]')
        sys.exit(1)

    location, check_in, check_out = sys.argv[1], sys.argv[2], sys.argv[3]
    prop_type = sys.argv[4] if len(sys.argv) >= 5 else "hotel"

    payload = {
        "location": location,
        "check_in": check_in,
        "check_out": check_out,
        "property_type": prop_type,
        "guests": {"adults": 2},
        "currency": os.environ.get("CURRENCY", "USD"),
        "limit": 5,
    }

    headers = {
        "Content-Type": "application/json",
        "Accept": "application/json",
        "User-Agent": "routeanyday-hotels-mcp-example/1.0",
    }
    if api_key := os.environ.get("ROUTEANYDAY_API_KEY", "").strip():
        headers["Authorization"] = f"Bearer {api_key}"

    req = urllib.request.Request(
        API_URL,
        data=json.dumps(payload).encode("utf-8"),
        headers=headers,
        method="POST",
    )
    with urllib.request.urlopen(req, timeout=25) as resp:
        data = json.loads(resp.read().decode("utf-8"))

    for i, stay in enumerate(data.get("results", []), 1):
        price = stay["price"]
        nightly = stay.get("price_per_night")
        rating = stay.get("rating")
        stars = stay.get("stars")
        meta = []
        if stars:
            meta.append(f"{stars}★")
        if rating:
            meta.append(f"{rating}/5")
        if stay.get("free_cancellation"):
            meta.append("Free cancel")
        rate_str = f"{price['currency']} {price['amount']} total"
        if nightly and nightly.get("amount"):
            rate_str = f"{nightly['currency']} {nightly['amount']}/night ({rate_str})"
        print(f"{i}. {stay['name']} — {rate_str}" + (f" [{' · '.join(meta)}]" if meta else ""))
        if stay.get("booking_url"):
            print(f"   View deal: {stay['booking_url']}")


if __name__ == "__main__":
    main()
