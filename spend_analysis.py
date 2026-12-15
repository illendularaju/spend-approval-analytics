"""
3-Year Spend Analysis - sample project (Python version of the Alteryx workflow).

This script uses fake sample data. It shows the steps I automate in Alteryx:
1. Load spend data.
2. Clean it: fix text, remove duplicates, drop rows with missing key fields.
3. Add a year column so the report covers 3 years.
4. Summarize spend by year, category, and supplier.
5. Save the summary for review.

Run:  python spend_analysis.py
"""

import pandas as pd

SAMPLE_FILE = "spend_sample.csv"
SUMMARY_FILE = "spend_summary.csv"


def load_data(path):
    return pd.read_csv(path, parse_dates=["spend_date"])


def clean_data(df):
    """Clean text fields, drop duplicates, and remove incomplete rows."""
    df = df.copy()
    df["supplier"] = df["supplier"].str.strip()
    df["category"] = (
        df["category"].str.strip().str.title().str.replace(r"^It\b", "IT", regex=True)
    )

    before = len(df)
    df = df.drop_duplicates(subset=["invoice_id"])
    after_dupes = len(df)

    df = df.dropna(subset=["supplier", "category", "amount_usd"])
    df = df[df["amount_usd"] > 0].copy()

    print(f"Rows loaded: {before}")
    print(f"Duplicate invoices removed: {before - after_dupes}")
    print(f"Incomplete or invalid rows removed: {after_dupes - len(df)}")
    print()
    return df


def summarize(df):
    df = df.copy()
    df["year"] = df["spend_date"].dt.year

    by_year = df.groupby("year", as_index=False)["amount_usd"].sum()
    by_year["amount_usd"] = by_year["amount_usd"].round(2)

    by_category = (
        df.groupby("category", as_index=False)["amount_usd"]
        .sum()
        .sort_values("amount_usd", ascending=False)
        .round(2)
    )

    top_suppliers = (
        df.groupby(["supplier", "category"], as_index=False)["amount_usd"]
        .sum()
        .sort_values("amount_usd", ascending=False)
        .round(2)
    )

    return df, by_year, by_category, top_suppliers


def main():
    df = load_data(SAMPLE_FILE)
    df = clean_data(df)
    df, by_year, by_category, by_supplier = summarize(df)

    print("SPEND BY YEAR (USD)")
    print(by_year.to_string(index=False))
    print()

    print("SPEND BY CATEGORY (USD)")
    print(by_category.to_string(index=False))
    print()

    print("SPEND BY SUPPLIER (USD)")
    print(by_supplier.to_string(index=False))
    print()

    df.to_csv(SUMMARY_FILE, index=False)
    print(f"Saved cleaned 3-year spend data to {SUMMARY_FILE}")


if __name__ == "__main__":
    main()
