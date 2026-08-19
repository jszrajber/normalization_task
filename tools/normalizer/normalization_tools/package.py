import pandas as pd
import re

UNIT_MAP = {
    "kg": ("kg", "waga"),
    "g": ("g", "waga"),
    "l": ("l", "objetosc"),
    "ml": ("ml", "objetosc"),
    "szt": ("szt", "sztuki"),
    "szt.": ("szt", "sztuki"),
    "op": ("op", "sztuki"),
    "rxn": ("rxn", "sztuki"),
    "reactions": ("rxn", "sztuki"),
    "test.": ("rxn", "sztuki"),
    "pack": ("szt", "sztuki"),
    "x": ("szt", "sztuki"),
    "-": (None, "nieznane"),
}


def normalize_package(val):
    if pd.isna(val):
        return None, None, "nieznane"

    raw = str(val).strip().lower()

    match = re.match(r"^x?(\d+)\s*-?\s*(.*)$", raw)

    if not match:
        return None, None, "nieznane"

    ilosc = float(match.group(1))
    jednostka_raw = match.group(2).strip()

    if jednostka_raw in UNIT_MAP:
        jednostka, typ = UNIT_MAP[jednostka_raw]
        return ilosc, jednostka, typ

    return ilosc, None, "nieznane"
