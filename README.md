# PROCESSIQ
### Intelligent Process Engineering & Manufacturing Analytics

**Turning Industrial Data into Engineering Intelligence.**

## About the Project

ProcessIQ is an Industrial Data Science and Process Engineering project focused on improving manufacturing efficiency through predictive analytics, machine learning and process optimisation.

The initial application focuses on pharmaceutical blister packaging, simulating a production environment targeting 100,000 blisters per batch.

The project integrates HMI alarm history, machine operating parameters, Python analytics, predictive modelling and Power BI to identify equipment inefficiencies and anticipate potential downtime.

## Project Objectives

- Analyse HMI alarms and identify recurring equipment faults.
- Investigate machine operating conditions and process instability.
- Predict potential equipment downtime using Machine Learning.
- Calculate and monitor Overall Equipment Effectiveness (OEE).
- Develop interactive manufacturing dashboards.
- Support data-driven maintenance and process optimisation.

## Industrial Case Study

| Parameter | Specification |
|---|---|
| Industry | Pharmaceutical |
| Process | Blister Packaging |
| Equipment | Blister Packaging Machine |
| Batch Target | 100,000 blisters |
| Ideal Speed | 300 blisters/minute |
| Data Sampling | 1-minute intervals |
| Prediction Horizon | 15 minutes |
| Dataset | Synthetic |

## Technology Stack

- Python
- Pandas and NumPy
- Matplotlib and Seaborn
- Scikit-learn
- Random Forest
- XGBoost
- Power BI
- Jupyter Notebook

## Predictive Analytics

The main objective is to develop a machine learning model that predicts whether an unplanned equipment stoppage will occur within the next 15 minutes.

The model investigates alarm frequency, sealing temperature, air pressure, machine speed, reject rates and microstop patterns.

## OEE Optimisation

ProcessIQ evaluates:

- Availability
- Performance
- Quality

**OEE = Availability × Performance × Quality**

## Development Roadmap

- [x] Synthetic manufacturing dataset.
- [x] HMI alarm history generation.
- [x] Machine telemetry generation.
- [x] Predictive feature engineering.
- [x] Initial Random Forest model.
- [x] Initial OEE calculations.
- [ ] Advanced alarm analytics.
- [ ] Root cause analysis.
- [ ] Predictive model optimisation.
- [ ] Power BI dashboard.
- [ ] Model validation.
- [ ] Manufacturing improvement business case.

## Project Vision

To demonstrate how Chemical Engineering, Process Engineering and Data Science can work together to transform industrial data into actionable engineering intelligence.

## Data Disclaimer

The initial datasets are synthetic and intended for portfolio development. Model results are based on simulated data and do not represent validated industrial performance.

Any pharmaceutical manufacturing implementation would require appropriate GMP, data integrity, cybersecurity and validation controls.

**ProcessIQ – Where Process Engineering Meets Data Intelligence.**
