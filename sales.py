"""Read either sales file without loading the entire CSV into memory."""
import csv
import gzip
from datetime import date
from decimal import Decimal
from pathlib import Path

ROOT = Path(__file__).resolve().parent
SAMPLE = ROOT / "data" / "synthetic_sales.csv"
LOCAL = ROOT / "Combined_2015_2016.csv"
REVIEW = ROOT / "data" / "sales_review_2015_2016.csv.gz"


def purchase_dates(path=SAMPLE, through=date(2016, 12, 31)):
    """Return distinct positive-sale dates by customer and first-level group."""
    histories = {}
    opener = gzip.open if Path(path).suffix == ".gz" else open
    with opener(path, "rt", encoding="utf-8-sig", newline="") as stream:
        rows = csv.DictReader(stream)
        amount = "Sales_Sign" if "Sales_Sign" in (rows.fieldnames or []) else "Оборот"
        required = {"Дата на фактурата", "Номер на Клиента", "ПГ1", amount}
        missing = required.difference(rows.fieldnames or [])
        if missing:
            raise ValueError(f"Missing columns: {sorted(missing)}")
        for row in rows:
            customer = row["Номер на Клиента"].strip()
            group = row["ПГ1"].strip()
            day = date.fromisoformat(row["Дата на фактурата"])
            if customer and group and day <= through and Decimal(row[amount]) > 0:
                histories.setdefault((customer, group), set()).add(day)
    return {key: sorted(days) for key, days in histories.items()}
