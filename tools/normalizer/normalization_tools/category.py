import pandas as pd

CATEGORY_MAP = {
    "plastiki lab.": "Plastik laboratoryjny",
    "laboratory plasticware": "Plastik laboratoryjny",
    "plastik laboratoryjny": "Plastik laboratoryjny",
    "sprzet jednorazowy": "Plastik laboratoryjny",

    "odczynniki": "Odczynniki chemiczne",
    "chemia laboratoryjna": "Odczynniki chemiczne",
    "chemicals": "Odczynniki chemiczne",
    "odczynniki chemiczne": "Odczynniki chemiczne",

    "pcr reagents": "Odczynniki PCR",
    "pcr - odczynniki": "Odczynniki PCR",
    "odczynniki pcr": "Odczynniki PCR",
    "odczynniki do pcr": "Odczynniki PCR",

    "pomiary": "Aparatura pomiarowa",
    "aparatura pomiarowa": "Aparatura pomiarowa",
    "sprzet pomiarowy": "Aparatura pomiarowa",
    "measuring equipment": "Aparatura pomiarowa",

    "izolacja dna": "Izolacja kwasów nukleinowych",
    "nucleic acid isolation": "Izolacja kwasów nukleinowych",
    "izolacja dna/rna": "Izolacja kwasów nukleinowych",
    "izolacja kwasow nukleinowych": "Izolacja kwasów nukleinowych",
}


def normalize_category(val):
    if pd.isna(val) or str(val).strip() == "":
        return "Nieskategoryzowane"
    key = str(val).strip().lower()
    return CATEGORY_MAP.get(key, "UNKNOWN")
