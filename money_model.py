import math


WALLET_NAMES = ("USD Cash", "Local Cash", "Mobile Money")
WALLET_ALIASES = {"ZiG Cash": "Local Cash", "EcoCash": "Mobile Money"}


def empty_wallets():
    return {name: {} for name in WALLET_NAMES}


def normalize_wallets(raw_wallets, local_code):
    wallets = empty_wallets()
    if not isinstance(raw_wallets, dict):
        return wallets

    for old_name, value in raw_wallets.items():
        name = WALLET_ALIASES.get(old_name, old_name)
        if name not in wallets:
            continue
        if isinstance(value, dict):
            entries = value.items()
        else:
            currency = "USD" if name == "USD Cash" else local_code
            entries = ((currency, value),)

        for currency, raw_amount in entries:
            try:
                amount = float(raw_amount)
            except (TypeError, ValueError):
                continue
            if math.isfinite(amount):
                wallets[name][str(currency).upper()] = amount
    return wallets


def add_balance(wallets, wallet_name, currency, amount):
    balances = wallets[wallet_name]
    code = currency.upper()
    balances[code] = balances.get(code, 0.0) + amount


def convert_to_usd(amount, currency, rates):
    if not math.isfinite(amount):
        return None
    if amount == 0:
        return 0.0
    rate = rates.get(currency.upper())
    if not rate or not math.isfinite(rate) or rate <= 0:
        return None
    return amount / rate


def total_in_usd(wallets, rates):
    total = 0.0
    for balances in wallets.values():
        for currency, amount in balances.items():
            converted = convert_to_usd(amount, currency, rates)
            if converted is None:
                return None
            total += converted
    return total


def format_balances(balances):
    if not balances:
        return "0"
    return "\n".join(
        f"{currency} {amount:,.2f}"
        for currency, amount in sorted(balances.items())
    )
