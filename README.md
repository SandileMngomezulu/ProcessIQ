# PROCESSIQ
### Intelligent Process Engineering & Manufacturing Analytics

**Turning Industrial Data into Engineering Intelligence.**

## About the project

ProcessIQ is an Industrial Data Science and Process Engineering portfolio project focused on predictive downtime analytics and Overall Equipment Effectiveness (OEE) optimisation in pharmaceutical blister packaging.

The initial case study simulates a packaging operation targeting 100,000 blisters per batch. It combines HMI-style alarm history, machine telemetry, downtime events and batch production records to explore how industrial data can support earlier fault detection and better operational decisions.

> **Data disclaimer:** All included plant data is synthetic. Machine speeds, process readings, alarm patterns, batch targets and model results are illustrative assumptions—not validated equipment specifications or real pharmaceutical production results.

## Objectives

- Analyse HMI alarm history and recurring alarm patterns.
- Explore relationships between operating signals and unplanned downtime.
- Engineer time-aware features using only information available at prediction time.
- Estimate whether an unplanned downtime event will start within the next 15 minutes.
- Calculate illustrative OEE and communicate manufacturing performance.
- Develop a foundation for a Power BI manufacturing dashboard.

## Simulated case study

| Parameter | Initial assumption |
|---|---|
| Industry | Pharmaceutical manufacturing |
| Process | Blister packaging |
| Equipment ID | BLISTER-01 |
| Batch target | 100,000 blisters |
| Nominal speed | 300 blisters/minute |
| Sampling interval | 1 minute |
| Simulation period | 30 days |
| Prediction horizon | Next 15 minutes |

These assumptions are for the synthetic portfolio case study only.

## Data included

### `data/raw/`
- `machine_telemetry.csv` — minute-level machine state and operating signals.
- `hmi_alarm_history.csv` — event-level alarm records.
- `downtime_events.csv` — simulated unplanned downtime events and causes.
- `production_batches.csv` — batch targets and simulated output.

### `data/processed/`
- `predictive_features.csv` — engineered features and 15-minute target label.
- `batch_oee.csv` — illustrative batch-level OEE calculations.

## Technology

Python, Pandas, NumPy, scikit-learn, Matplotlib, Seaborn, Jupyter Notebook and Power BI (dashboard development planned).

## Repository structure

```text
ProcessIQ/
├── data/
│   ├── raw/
│   └── processed/
├── notebooks/
├── src/
├── models/
├── reports/
├── dashboard/
├── requirements.txt
└── README.md
```

## Run the starter pipeline

Python 3.10+ is recommended.

```bash
python -m venv .venv
# Windows PowerShell:
.venv\Scripts\Activate.ps1
# macOS/Linux:
source .venv/bin/activate

pip install -r requirements.txt
python src/feature_engineering.py
python src/train_model.py
python src/oee_calculation.py
```

Run commands from the repository root. The included CSV data is already generated; the `data_generation.py` file is a placeholder for future enhancements to the synthetic data generator.

## Predictive modelling approach

The baseline model uses a chronological train/test split. At each eligible minute, the target is positive when an unplanned downtime event starts during the following 1–15 minutes. Features are backward-looking rolling statistics and alarm counts.

The initial Random Forest metrics are recorded in `reports/model_evaluation/metrics.json`. Because the dataset is synthetic and contains deliberately simulated precursor patterns, these results must not be represented as expected real-world performance. Further work should test across separate time periods, batches and simulated failure scenarios, and assess false alerts per shift, precision, recall, PR-AUC and warning lead time.

## OEE considerations

OEE is calculated as:

**OEE = Availability × Performance × Quality**

The included calculation is illustrative. A real site implementation must agree on planned production time, ideal cycle time, minor-stop treatment, quality counts and downtime classification with Production, Engineering and Quality.

## Development roadmap

- [x] Generate synthetic HMI alarm, telemetry, downtime and batch datasets.
- [x] Engineer initial time-window features and 15-minute labels.
- [x] Train and evaluate a baseline Random Forest model.
- [x] Produce illustrative batch OEE calculations.
- [ ] Perform alarm Pareto and alarm-sequence analysis.
- [ ] Expand the case study to forming, feeding, sealing, inspection and cutting stations.
- [ ] Compare Random Forest, XGBoost and simpler baselines.
- [ ] Evaluate alert thresholds and false-alert burden.
- [ ] Build the Power BI dashboard.
- [ ] Document an operational validation and GMP impact assessment.

## GMP, data integrity and safety

This repository is a portfolio prototype and is not validated for use in a GMP environment. Any real deployment would require site approval, appropriate data integrity and cybersecurity controls, risk assessment, documented change control and validation. The model is decision support only; it must not control equipment, alter validated process settings or release product.

## Project vision

To demonstrate how Chemical Engineering, Process Engineering and Data Science can work together to transform industrial data into actionable engineering intelligence.

**ProcessIQ — Where Process Engineering Meets Data Intelligence.**
