from tools.normalizer.normalizer import normalize

file = "Data_katalog_probka.csv"

if __name__ == "__main__":
    df = normalize(file)

    print(f"Liczba wierszy po normalizacji i dedup: {len(df)}")
    print("\n--- Kategorie ---")
    print(df["kategoria"].value_counts())
    print("\n--- Pozycje z nieznaną jednostką opakowania ---")
    print(df[df["opakowanie_typ"] == "nieznane"][["nazwa", "nr_katalogowy"]])
    print("\n--- Pierwsze 5 wierszy ---")
    print(df.head())