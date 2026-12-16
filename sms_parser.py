import math
import re


_NUMBER = r"([0-9][0-9,]*(?:\.[0-9]{1,2})?)"
_AMOUNT_MARKER = re.compile(
    r"(?:amount|received|credited|sent|paid|transferred|deposit(?:ed)?|"
    r"withdrawn|debit(?:ed)?)\D{0,32}" + _NUMBER,
    re.IGNORECASE,
)
_CURRENCY_MARKER = re.compile(
    r"(?:USD|ZWG|ZWL|ZAR|KES|UGX|TZS|NGN|GHS|XOF|XAF|MWK|ZMW|BWP|RWF|"
    r"MZN|NAD|KSh|R|₦|₵)\s*" + _NUMBER + r"|" + _NUMBER
    + r"\s*(?:USD|ZWG|ZWL|ZAR|KES|UGX|TZS|NGN|GHS|XOF|XAF|MWK|ZMW|BWP|"
    r"RWF|MZN|NAD|KSh)",
    re.IGNORECASE,
)
_ANY_NUMBER = re.compile(r"(?<![A-Za-z0-9])" + _NUMBER + r"(?![A-Za-z0-9])")


def suggest_sms_amount(message):
    if not message or not message.strip():
        raise ValueError("Paste an SMS first")

    match = _AMOUNT_MARKER.search(message)
    if match is None:
        match = _CURRENCY_MARKER.search(message)
    if match is None:
        match = _ANY_NUMBER.search(message)
    if match is None:
        raise ValueError("No amount found; enter the amount manually")

    value = next(group for group in match.groups() if group is not None)
    amount = float(value.replace(",", ""))
    if not math.isfinite(amount) or amount <= 0:
        raise ValueError("Enter a valid positive amount")
    return amount
