# Foundation Project — U.S. Oil Production Forecasting (SARIMAX, deployed on AWS)

**Term:** Term 4 · **Subject:** Foundation Project

## Situation / Objective
Energy planners, investors, and policymakers need reliable production forecasts to plan supply, storage, and investment decisions. The task was to forecast U.S. monthly crude oil production (2008–2025) for both a 6-month and a 24-month horizon.

## Task
- Build a time-series forecasting pipeline for U.S. oil production using macro-economic covariates (industrial production, CPI, etc.).
- Produce short-term (6-month) and long-term (24-month) forecasts.
- Package and deploy the model as a usable application.

## Actions
- Performed EDA and preprocessing on the oil production series and its macroeconomic covariates.
- Built and evaluated a SARIMAX forecasting model (with an LSTM variant explored as well), tuned for both short- and long-term horizons.
- Packaged the final model behind a Streamlit/FastAPI-style app, containerized it with Docker, and deployed it.

## Results / Summary
A working SARIMAX-based forecasting pipeline with short- and long-term production forecasts, deployed as a containerized application — plus an LSTM variant explored as a comparison model.

## Repository contents
- `Final Review/FP_Sarimax.ipynb`, `Final Review/Model/oil_production2.ipynb` — model development.
- `Final Review/Model/train_lstm_x.ipynb`, `lstm_x_forecast.py` — LSTM comparison model.
- `Final Review/Submission/` — final notebook, app, Dockerfile, and Sam's own `Readme.md`.
- `deployment_app/` — the deployment code recovered from a separate zip archive (`forecast.py`, `app.py`, `Dockerfile`, `requirements.txt`).

> **Note:** Trained model binaries (`sarimax_final_model.pkl`, ~39MB) are still present in this project because they're genuine model artifacts rather than raw data — consider Git LFS if repo size becomes an issue, or add them to .gitignore if you'd rather keep the repo lightweight.

