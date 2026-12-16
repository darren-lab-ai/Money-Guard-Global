import json
import math
import os
from datetime import datetime, timezone
from urllib.error import URLError
from urllib.request import Request, urlopen


RATE_URLS = (
    "https://open.er-api.com/v6/latest/USD",
    "https://api.exchangerate-api.com/v4/latest/USD",
    "https://api.exchangerate.host/latest?base=USD",
)


class RateUnavailableError(Exception):
    pass


def parse_rates(payload):
    if not isinstance(payload, dict) or payload.get("result") == "error":
        raise ValueError("Invalid response")

    raw_rates = payload.get("rates") or payload.get("conversion_rates") or payload
    if not isinstance(raw_rates, dict):
        raise ValueError("No rates in response")

    rates = {}
    for code, value in raw_rates.items():
        try:
            rate = float(value)
        except (TypeError, ValueError):
            continue
        if math.isfinite(rate) and rate > 0:
            rates[str(code).upper()] = rate
    if not rates:
        raise ValueError("No usable rates in response")
    rates["USD"] = 1.0
    return rates


def fetch_latest_rates():
    errors = []
    headers = {
        "Accept": "application/json",
        "User-Agent": "Money-Guard-Android",
    }
    for url in RATE_URLS:
        try:
            request = Request(url, headers=headers)
            with urlopen(request, timeout=8) as response:
                payload = json.loads(response.read().decode("utf-8"))
            rates = parse_rates(payload)
            source = url.split("/")[2]
            updated_at = datetime.now(timezone.utc).isoformat(timespec="seconds")
            return rates, source, updated_at
        except (URLError, TimeoutError, OSError, ValueError) as error:
            errors.append(f"{url.split('/')[2]}: {error}")
    raise RateUnavailableError("; ".join(errors))


def load_rate_cache(path):
    if not os.path.exists(path):
        return {}, None, None
    with open(path, encoding="utf-8") as cache_file:
        data = json.load(cache_file)
    if isinstance(data, dict) and isinstance(data.get("rates"), dict):
        return parse_rates(data["rates"]), data.get("source"), data.get("updated_at")
    if isinstance(data, dict):
        return parse_rates(data), None, None
    raise ValueError("Invalid rate cache")


def save_rate_cache(path, rates, source, updated_at):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    temporary_path = f"{path}.tmp"
    with open(temporary_path, "w", encoding="utf-8") as cache_file:
        json.dump(
            {
                "rates": rates,
                "source": source,
                "updated_at": updated_at,
            },
            cache_file,
        )
    os.replace(temporary_path, path)
