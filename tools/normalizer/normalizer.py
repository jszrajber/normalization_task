import pandas as pd
from tools.normalizer.normalization_tools.price import normalize_amount_field
from tools.normalizer.normalization_tools.category import normalize_category
from tools.normalizer.normalization_tools.catalog_number import normalize_catalog_number
from tools.normalizer.normalization_tools.package import normalize_package
from tools.normalizer.normalization_tools.dedup import deduplicate


def normalize(file):
    df = pd.read_csv(file, sep=None, engine="python")

    df.columns = df.columns.str.strip().str.lower()
    df["cena"] = df["cena"].apply(normalize_amount_field)
    df["kategoria"] = df["kategoria"].apply(normalize_category)
    df["nr_katalogowy"] = df["nr_katalogowy"].apply(normalize_catalog_number)

    df[["opakowanie_ilosc", "opakowanie_jednostka", "opakowanie_typ"]] = df["opakowanie"].apply(
        lambda v: pd.Series(normalize_package(v))
    )
    df = df.drop(columns=["opakowanie"])
    df = deduplicate(df)

    print(df.columns)
    return df
