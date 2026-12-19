"""Train and evaluate a chronological Random Forest downtime-risk model."""
from pathlib import Path
import json
import joblib
import pandas as pd
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import (
    classification_report, confusion_matrix, average_precision_score,
    roc_auc_score, precision_score, recall_score
)

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data" / "processed" / "predictive_features.csv"
MODEL_DIR = ROOT / "models"
REPORT_DIR = ROOT / "reports" / "model_evaluation"
MODEL_DIR.mkdir(exist_ok=True)
REPORT_DIR.mkdir(parents=True, exist_ok=True)

df = pd.read_csv(DATA, parse_dates=["timestamp"]).sort_values("timestamp")
features = [
    "machine_speed_bpm", "sealing_temperature_c", "air_pressure_bar",
    "reject_rate", "vibration_index", "microstop_flag",
    "alarm_count_5min", "alarm_count_15min",
    "temperature_std_15min", "pressure_std_15min",
    "speed_mean_5min", "speed_change_5min",
    "microstop_count_15min", "reject_rate_mean_15min"
]
target = "downtime_next_15min"

# Chronological holdout: earlier 80% for training, latest 20% for testing.
cut = int(len(df) * 0.8)
train, test = df.iloc[:cut], df.iloc[cut:]
X_train, y_train = train[features], train[target]
X_test, y_test = test[features], test[target]

model = RandomForestClassifier(
    n_estimators=100, max_depth=10, min_samples_leaf=5,
    class_weight="balanced_subsample", random_state=42, n_jobs=2
)
model.fit(X_train, y_train)
prob = model.predict_proba(X_test)[:, 1]

# Starting threshold only; tune against maintenance capacity and missed-event cost.
threshold = 0.50
pred = (prob >= threshold).astype(int)

metrics = {
    "test_rows": int(len(test)),
    "positive_rate_test": float(y_test.mean()),
    "threshold": threshold,
    "precision": float(precision_score(y_test, pred, zero_division=0)),
    "recall": float(recall_score(y_test, pred, zero_division=0)),
    "average_precision_pr_auc": float(average_precision_score(y_test, prob)),
    "roc_auc": float(roc_auc_score(y_test, prob)) if y_test.nunique() > 1 else None,
    "confusion_matrix_tn_fp_fn_tp": confusion_matrix(y_test, pred).ravel().tolist(),
    "classification_report": classification_report(y_test, pred, zero_division=0, output_dict=True)
}
joblib.dump({"model": model, "features": features, "threshold": threshold},
            MODEL_DIR / "downtime_model.joblib")
(REPORT_DIR / "metrics.json").write_text(json.dumps(metrics, indent=2))
pd.DataFrame({"timestamp": test["timestamp"], "actual": y_test, "risk_probability": prob,
              "predicted_alert": pred}).to_csv(REPORT_DIR / "test_predictions.csv", index=False)

print(json.dumps({k: v for k, v in metrics.items() if k != "classification_report"}, indent=2))
print("\nClassification report:")
print(classification_report(y_test, pred, zero_division=0))
