"""Minimal Python client example for https://registerapi.de."""

import json
from urllib.request import Request, urlopen

BASE_URL = "https://registerapi.de"
API_KEY = ""  # Optional: grab a free sandbox key at https://registerapi.de


def fetch_demo(slug: str) -> dict:
    headers = {"Accept": "application/json"}
    if API_KEY:
        headers["X-API-Key"] = API_KEY
    req = Request(f"{BASE_URL}/v1/demo/{slug}", headers=headers)
    with urlopen(req, timeout=10) as resp:
        return json.loads(resp.read().decode("utf-8"))


if __name__ == "__main__":
    for slug in ("muster-gmbh", "beispiel-egbr"):
        print(f"=== {slug} ===")
        print(json.dumps(fetch_demo(slug), indent=2, ensure_ascii=False))
