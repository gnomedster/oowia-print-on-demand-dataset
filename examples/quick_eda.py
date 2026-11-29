"""A small EDA demo. Downloads data.csv from Hugging Face on first run."""

import pandas as pd

from load_data import load_from_huggingface


def main() -> None:
    df = load_from_huggingface()

    print("Shape:", df.shape)
    print("\nColumns:")
    for name in df.columns:
        print(" -", name)

    if "DELIVERY STATUS" in df.columns:
        print("\nDelivery status counts:")
        print(df["DELIVERY STATUS"].value_counts(dropna=False).to_string())

    if "ORDER DATE" in df.columns:
        dates = pd.to_datetime(df["ORDER DATE"], format="%d-%m-%Y", errors="coerce")
        print("\nDate range:", dates.min().date(), "to", dates.max().date())

    if "ORDER VALUE" in df.columns:
        values = pd.to_numeric(df["ORDER VALUE"], errors="coerce")
        print("\nOrder value summary (INR):")
        print(values.describe().to_string())


if __name__ == "__main__":
    main()
