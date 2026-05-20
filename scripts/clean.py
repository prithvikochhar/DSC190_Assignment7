import pandas as pd
from datetime import datetime

VALID_EVENT_TYPES = {"click", "scroll", "login", "view", "purchase"}


def parse_timestamp(ts: str) -> str | None:
    formats = [
        "%Y-%m-%dT%H:%M:%S.%f",
        "%Y-%m-%dT%H:%M:%S",
        "%Y-%m-%d %H:%M:%S",
        "%m/%d/%Y %H:%M:%S",
    ]
    for fmt in formats:
        try:
            return datetime.strptime(ts, fmt).strftime("%Y-%m-%dT%H:%M:%S")
        except ValueError:
            continue
    return None


def main() -> None:
    df = pd.read_csv("data/raw/events.csv")

    # Drop rows with any missing fields
    df = df.dropna()
    df = df[df["user_id"].astype(str).str.strip() != ""]
    df = df[df["timestamp"].astype(str).str.strip() != ""]
    df = df[df["event_type"].astype(str).str.strip() != ""]
    df = df[df["duration_seconds"].astype(str).str.strip() != ""]

    # Normalize event_type to lowercase and keep only valid types
    df["event_type"] = df["event_type"].astype(str).str.strip().str.lower()
    df = df[df["event_type"].isin(VALID_EVENT_TYPES)]

    # Convert duration_seconds to numeric and drop non-positive
    df["duration_seconds"] = pd.to_numeric(df["duration_seconds"], errors="coerce")
    df = df.dropna(subset=["duration_seconds"])
    df = df[df["duration_seconds"] > 0]

    # Normalize timestamps
    df["timestamp"] = df["timestamp"].astype(str).str.strip()
    df["timestamp"] = df["timestamp"].apply(parse_timestamp)
    df = df.dropna(subset=["timestamp"])

    df.to_csv("data/clean/events.csv", index=False)
    print(f"Clean: {len(df)} rows written to data/clean/events.csv")


if __name__ == "__main__":
    main()
