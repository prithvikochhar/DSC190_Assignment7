import os

import pandas as pd


def main() -> None:
    os.makedirs("data/features", exist_ok=True)
    df = pd.read_csv("data/transformed/events.csv")
    df["duration_minutes"] = df["duration_seconds"] / 60
    df["weekday"] = pd.to_datetime(df["date"]).dt.strftime("%A")
    df.to_csv("data/features/events.csv", index=False)
    print(f"Features: {len(df)} rows written to data/features/events.csv")


if __name__ == "__main__":
    main()
