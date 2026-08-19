import re


def normalize_base_number(nr):
    if nr is None:
        return nr
    return re.sub(r"(-\d{1,2}|[A-Z])$", "", nr)


def deduplicate(df):
    df = df.assign(_missing=df.isna().sum(axis=1))
    df["_base"] = df["nr_katalogowy"].apply(normalize_base_number)
    df = df.sort_values("_missing").drop_duplicates(subset="_base", keep="first")
    return df.drop(columns=["_missing", "_base"]).reset_index(drop=True)