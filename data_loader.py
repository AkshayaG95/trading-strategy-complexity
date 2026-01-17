#CSV parsing and dataclass creation
import csv
from datetime import datetime
from typing import List

from models import MarketDataPoint


def load_market_data(csv_path: str) -> List[MarketDataPoint]:
    data: List[MarketDataPoint] = []

    with open(csv_path, mode="r", newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)

        expected_cols = {"timestamp", "symbol", "price"}
        if reader.fieldnames is None or not expected_cols.issubset(set(reader.fieldnames)):
            raise ValueError(
                f"CSV must contain columns {sorted(expected_cols)}. Found: {reader.fieldnames}"
            )

        for row in reader:
            data.append(
                MarketDataPoint(
                    timestamp=datetime.fromisoformat(row["timestamp"].strip()),
                    symbol=row["symbol"].strip(),
                    price=float(row["price"].strip()),
                )
            )

    return data
