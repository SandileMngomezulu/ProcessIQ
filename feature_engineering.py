"""Create leakage-aware time-window features and 15-minute downtime labels."""
from pathlib import Path
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
RAW = ROOT / "data" / "raw"
OUT = ROOT / "data" / "processed" / "predictive_features.csv"

telemetry = pd.read_csv(RAW / "machine_telemetry.csv", parse_dates=["timestamp"])
alarms = pd.read_csv(RAW / "hmi_alarm_history.csv", parse_dates=["timestamp"])
downtime = pd.read_csv(RAW / "downtime_events.csv", parse_dates=["start_timestamp", "end_timestamp"])

telemetry = telemetry.sort_values("timestamp").set_index("timestamp")
alarms = alarms.sort_values("timestamp").set_index("timestamp")

# Alarm counts are backward-looking: only alarms already observed are included.
alarm_counts = alarms["alarm_code"].resample("1min").count().rename("alarm_count_1min")
telemetry = telemetry.join(alarm_counts, how="left")
telemetry["alarm_count_1min"] = telemetry["alarm_count_1min"].fillna(0)

for window in ["5min", "15min"]:
    telemetry[f"alarm_count_{window}"] = (
        telemetry["alarm_count_1min"].rolling(window, min_periods=1).sum()
    )

# Rolling statistics use current and past observations only.
telemetry["temperature_std_15min"] = telemetry["sealing_temperature_c"].rolling(15, min_periods=3).std()
telemetry["pressure_std_15min"] = telemetry["air_pressure_bar"].rolling(15, min_periods=3).std()
telemetry["speed_mean_5min"] = telemetry["machine_speed_bpm"].rolling(5, min_periods=1).mean()
telemetry["speed_change_5min"] = telemetry["machine_speed_bpm"] - telemetry["speed_mean_5min"]
telemetry["microstop_count_15min"] = telemetry["microstop_flag"].rolling(15, min_periods=1).sum()
telemetry["reject_rate_mean_15min"] = telemetry["reject_rate"].rolling(15, min_periods=1).mean()


# Label = 1 if an unplanned downtime STARTS in the next 15 minutes.
# Vectorized future window: t+1 through t+15; current minute excluded.
starts = pd.Series(0, index=telemetry.index, dtype="int8")
for ts in downtime["start_timestamp"]:
    if ts in starts.index:
        starts.loc[ts] = 1
telemetry["downtime_next_15min"] = (
    starts.shift(-1).iloc[::-1].rolling(15, min_periods=1).max().iloc[::-1]
).fillna(0).astype("int8")
# Remove the final 15 observations because their full prediction horizon is unavailable.
telemetry = telemetry.iloc[:-15]
telemetry = telemetry.reset_index()
telemetry = telemetry[telemetry["planned_production"].eq(1)]
telemetry = telemetry[telemetry["machine_state"].isin(["Running", "Microstop"])]
telemetry = telemetry.dropna(subset=["temperature_std_15min", "pressure_std_15min"])
OUT.parent.mkdir(parents=True, exist_ok=True)
telemetry.to_csv(OUT, index=False)
print(f"Saved {len(telemetry):,} rows to {OUT}")
