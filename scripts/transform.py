import os

import pandas as pd


def main() -> None:
    os.makedirs("data/transformed", exist_ok=True)
    df = pd.read_csv("data/clean/events.csv")
    df["date"] = pd.to_datetime(df["timestamp"]).dt.strftime("%Y-%m-%d")
    df.to_csv("data/transformed/events.csv", index=False)
    print(f"Transform: {len(df)} rows written to data/transformed/events.csv")


if __name__ == "__main__":
    main()
