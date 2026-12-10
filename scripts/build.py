#!/usr/bin/env python3
"""Rebuild published CSVs from the archived ECB snapshot, without network access."""
import csv
from decimal import Decimal
from pathlib import Path
P = Path(__file__).resolve().parents[1]
DENOM = {"50P0": 5, "10P1": 10, "20P1": 20, "50P1": 50, "10P2": 100, "20P2": 200, "50P2": 500}
rows = list(csv.DictReader((P / "archive/ecb-bkn.csv").open()))
assert len(rows) == 2384, "Snapshot row count changed"
totals, details = [], []
for r in rows:
    assert r["FREQ"] == "M" and r["REF_AREA"] == "U2" and r["BKN_ITEM"] == "NC10"
    assert r["BKN_TYPE"] == "B" and r["BKN_SERIES"] == "AS" and r["DATA_TYPE_BKN"] == "S"
    assert r["UNIT"] == "EUR" and r["UNIT_MULT"] == "3" and r["OBS_STATUS"] == "A"
    value = Decimal(r["OBS_VALUE"]) * 1000
    assert value == value.to_integral_value(), "Unexpected fractional euro"
    if r["BKN_DENOM"] == "ALLD":
        totals.append((r["TIME_PERIOD"], int(value)))
    else:
        details.append((r["TIME_PERIOD"], DENOM[r["BKN_DENOM"]], int(value)))
assert len(totals) == 298 and len(details) == 2086
for month, value in totals:
    assert sum(v for m, d, v in details if m == month) == value, month
for name, header, values in [
    ("monthly-total.csv", ["month", "value_eur"], totals),
    ("monthly-denominations.csv", ["month", "denomination_eur", "value_eur"], details),
]:
    with (P / "data" / name).open("w", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(header)
        w.writerows(sorted(values))
print("Built 298 total observations and 2,086 denomination observations; all monthly denomination sums match exactly.")

# Values transcribed from ECB SPACE 2026 Chart 5a, cash and cards only.
with (P / "archive/ecb-space2026-chart5a-transcription.csv").open() as f:
    payments = list(csv.DictReader(f))
assert len(payments) == 5
with (P / "data/payment-shares.csv").open("w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=["year", "cash_pct", "cards_pct"], lineterminator="\n")
    w.writeheader()
    w.writerows(payments)
print("Copied five survey-year cash and card payment shares from the archived chart transcription.")
