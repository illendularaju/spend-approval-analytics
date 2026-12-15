"""
Spend Approval Lag and Savings Analysis - sample project.

This script uses fake sample data. It shows the method I use to:
1. Measure the time a spend request waits at each approval level.
2. Find where the delays are.
3. Compare claimed savings with verified savings.

Run:  python approval_lag_analysis.py
"""

import pandas as pd

SAMPLE_FILE = "sample_approvals.csv"
DELAY_LIMIT_DAYS = 7  # A step longer than this counts as a delay.

DATE_COLUMNS = [
    "submitted_date",
    "level1_date",
    "level2_date",
    "level3_xlt_date",
]


def load_data(path):
    df = pd.read_csv(path, parse_dates=DATE_COLUMNS)
    return df


def add_wait_days(df):
    """Add the number of days a request spends at each approval level."""
    df = df.copy()
    df["wait_level1_days"] = (df["level1_date"] - df["submitted_date"]).dt.days
    df["wait_level2_days"] = (df["level2_date"] - df["level1_date"]).dt.days
    df["wait_level3_days"] = (df["level3_xlt_date"] - df["level2_date"]).dt.days
    df["total_wait_days"] = (
        df["level3_xlt_date"] - df["submitted_date"]
    ).dt.days
    return df


def wait_summary(df, columns):
    """Average, median, and delay count for each approval level."""
    rows = []
    for col in columns:
        level = col.replace("wait_", "").replace("_days", "")
        values = df[col]
        rows.append(
            {
                "approval_level": level,
                "requests": int(values.notna().sum()),
                "avg_days": round(values.mean(), 1),
                "median_days": round(values.median(), 1),
                "max_days": int(values.max()),
                "delayed_over_limit": int((values > DELAY_LIMIT_DAYS).sum()),
            }
        )
    return pd.DataFrame(rows)


def savings_check(df):
    """Compare claimed savings with verified savings."""
    df = df.copy()
    df["savings_gap_usd"] = df["savings_claimed_usd"] - df["savings_verified_usd"]
    df["verified_ratio_pct"] = (
        df["savings_verified_usd"] / df["savings_claimed_usd"] * 100
    ).round(1)
    return df


def main():
    df = load_data(SAMPLE_FILE)
    df = add_wait_days(df)
    df = savings_check(df)

    print("SPEND APPROVAL LAG ANALYSIS (sample data)")
    print("=" * 55)
    print(f"Requests: {len(df)}   Delay limit: {DELAY_LIMIT_DAYS} days")
    print()

    print("Time spent at each approval level")
    summary = wait_summary(
        df,
        ["wait_level1_days", "wait_level2_days", "wait_level3_days", "total_wait_days"],
    )
    print(summary.to_string(index=False))
    print()

    slowest_step = summary.iloc[:-1].sort_values("avg_days", ascending=False).iloc[0]
    print(
        f"Slowest step: {slowest_step['approval_level']} "
        f"(average {slowest_step['avg_days']} days)"
    )
    print()

    print("Average wait by category and approval level (days)")
    by_category = (
        df.groupby("category")[["wait_level1_days", "wait_level2_days", "wait_level3_days"]]
        .mean()
        .round(1)
    )
    print(by_category.to_string())
    print()

    print("Savings check: claimed vs verified")
    total_claimed = int(df["savings_claimed_usd"].sum())
    total_verified = int(df["savings_verified_usd"].sum())
    total_gap = total_claimed - total_verified
    ratio = round(total_verified / total_claimed * 100, 1)
    print(f"Total claimed : ${total_claimed:,.0f}")
    print(f"Total verified: ${total_verified:,.0f}")
    print(f"Gap           : ${total_gap:,.0f}")
    print(f"Verified ratio: {ratio}%")
    print()

    print("Requests with the largest savings gap")
    top_gap = df.sort_values("savings_gap_usd", ascending=False)[
        ["request_id", "category", "savings_claimed_usd", "savings_verified_usd", "savings_gap_usd"]
    ].head(3)
    print(top_gap.to_string(index=False))

    df.to_csv("analyzed_approvals.csv", index=False)
    print()
    print("Saved detailed results to analyzed_approvals.csv")


if __name__ == "__main__":
    main()
