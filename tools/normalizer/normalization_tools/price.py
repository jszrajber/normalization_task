import pandas as pd

CURRENCY_MAP = {
    "pln": "PLN",
    "zl": "PLN",
    "zł": "PLN",
    "zloty": "PLN",
    "złoty": "PLN",
    "złotych": "PLN",
    "zlotych": "PLN",
    "pl": "PLN",
    "": "PLN",  # In case of missing value - PLN
}


def normalize_currency(val):
    if pd.isna(val):    # In case of missing value - PLN
        return "PLN"
    key = str(val).strip().lower()
    return CURRENCY_MAP.get(key, "UNKNOWN")


def normalize_amount_field(val):
    if pd.isna(val):
        return None
    parts = str(val).strip().split()
    amount = float(parts[0].replace(",", "."))
    currency = normalize_currency(parts[1]) if len(parts) == 2 else "PLN"
    return f"{amount:.2f} {currency}"
