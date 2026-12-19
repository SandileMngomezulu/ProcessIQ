"""Calculate illustrative batch-level OEE using the simulated minute records."""
from pathlib import Path
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
telemetry = pd.read_csv(ROOT / "data/raw/machine_telemetry.csv", parse_dates=["timestamp"])
batches = pd.read_csv(ROOT / "data/raw/production_batches.csv")

IDEAL_RATE_BPM = 300.0

# Planned production minutes exclude scheduled planned stops.
minute_summary = telemetry.groupby("batch_id").agg(
    planned_minutes=("planned_production", "sum"),
    unplanned_downtime_minutes=("machine_state", lambda s: (s == "Unplanned Downtime").sum()),
    microstop_minutes=("machine_state", lambda s: (s == "Microstop").sum())
).reset_index()

oee = batches.merge(minute_summary, on="batch_id", how="left")
oee["operating_minutes"] = (
    oee["planned_minutes"] - oee["unplanned_downtime_minutes"]
).clip(lower=0)

oee["availability"] = (
    oee["operating_minutes"] / oee["planned_minutes"].replace(0, pd.NA)
)
oee["performance"] = (
    oee["actual_units"] /
    (IDEAL_RATE_BPM * oee["operating_minutes"].replace(0, pd.NA))
).clip(upper=1.0)
oee["quality"] = (
    oee["good_units"] / oee["actual_units"].replace(0, pd.NA)
)
oee["oee"] = oee["availability"] * oee["performance"] * oee["quality"]

cols = [
    "batch_id", "planned_units", "actual_units", "good_units",
    "planned_minutes", "unplanned_downtime_minutes",
    "microstop_minutes", "availability", "performance", "quality", "oee"
]
out = ROOT / "data/processed/batch_oee.csv"
oee[cols].to_csv(out, index=False)
print(oee[cols].head(10).to_string(index=False))
print(f"\nSaved batch OEE to {out}")
print("Note: this is an illustrative OEE calculation; confirm site definitions for planned stops and microstops.")
