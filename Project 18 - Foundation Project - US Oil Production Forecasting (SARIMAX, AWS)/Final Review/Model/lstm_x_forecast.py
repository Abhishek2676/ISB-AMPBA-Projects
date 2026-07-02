#!/usr/bin/env python3
"""
LSTM-X forecast script.

Run from this folder:

    python lstm_x_forecast.py --file us_oil_production_data_new.csv --steps 12
"""

import argparse
import logging
from pathlib import Path
import pickle

import numpy as np
import pandas as pd
import tensorflow as tf
from sklearn.preprocessing import MinMaxScaler
import joblib

# try to import matplotlib only if needed
try:
    import matplotlib.pyplot as plt
except Exception:
    plt = None

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s — %(levelname)s — %(message)s"
)

# -------------------------------------------------------
# EconDB name mapping (wide format)
# -------------------------------------------------------
NAME_MAP = {
    "Real gross domestic product": "real_gdp",
    "Gross domestic product": "gdp",
    "Consumer price index": "cpi",
    "Unemployment": "unemployment",
    "Retail trade": "retail_trade",
    "Industrial production": "industrial_production",
    "Government balance": "government_balance",
    "Government debt": "government_debt",
    "Current account balance": "current_account_balance",
    "Net international investment position": "niip",
    "Long term yield": "long_term_yield",
    "House price": "house_price",
    "Oil production": "oil_production",
    "Population": "population",
}

def _row_to_series_wide(row: pd.Series) -> pd.Series:
    """Convert one EconDB 'indicator' row into a monthly time series."""
    indicator = row["indicator"]
    col_name = NAME_MAP.get(indicator, indicator.lower().replace(" ", "_"))

    s = row.drop(["indicator", "Units"], errors="ignore")
    s.index = [c.replace("Sept", "Sep") for c in s.index]
    dates = pd.to_datetime(s.index, format="%b-%y")

    vals = pd.to_numeric(s.astype(str).str.replace(" ", ""), errors="coerce")
    return pd.Series(vals.values, index=dates, name=col_name)

# -------------------------------------------------------
# Cleaning / ETL
# -------------------------------------------------------
def clean_and_prepare(df_raw: pd.DataFrame) -> pd.DataFrame:
    """
    Clean raw dataframe for LSTM-X.

    Supports:
      1) Tall file with 'date' column
      2) Wide EconDB file with 'indicator' + month columns
    """
    df = df_raw.copy()
    df.columns = [str(c).strip().replace("\ufeff", "") for c in df.columns]
    lower_cols = [c.lower() for c in df.columns]

    # ---- Case 1: tall file with date ----
    if "date" in lower_cols:
        logging.info("Detected tall file with 'date' column.")
        df.columns = (
            df.columns.str.strip()
            .str.lower()
            .str.replace(" ", "_")
            .str.replace(r"[^0-9a-zA-Z_]+", "", regex=True)
        )
        if "date" not in df.columns:
            raise ValueError("Tall file detected but no 'date' column after cleaning.")

        df["date"] = pd.to_datetime(df["date"], errors="coerce")
        bad = df["date"].isna().sum()
        if bad:
            logging.warning("%d rows with invalid dates dropped", bad)
        df = df.dropna(subset=["date"]).set_index("date").sort_index()

        for col in df.columns:
            df[col] = (
                df[col].astype(str)
                .str.replace(" ", "", regex=False)
                .str.replace(",", "", regex=False)
                .str.replace(r"[^0-9.\-]", "", regex=True)
            )
            df[col] = pd.to_numeric(df[col], errors="coerce")

        df = df.ffill().bfill()

    # ---- Case 2: wide EconDB ----
    elif "indicator" in df.columns:
        logging.info("Detected wide EconDB file; converting to monthly time series...")
        series_list = [_row_to_series_wide(r) for _, r in df.iterrows()]
        df = pd.concat(series_list, axis=1).sort_index()
        df = df.ffill().bfill().dropna(how="all")
    else:
        raise ValueError(
            f"Unknown schema. Columns={list(df.columns)}. "
            "Need either a 'date' column (tall) or 'indicator' column (wide)."
        )

    if "oil_production" not in df.columns:
        raise ValueError("Cleaned dataframe must contain 'oil_production' column.")

    if len(df) < 84:
        raise ValueError(f"Not enough data: {len(df)} months (min 84).")

    # Add event_flag exogenous
    roll6 = df["oil_production"].rolling(6).mean()
    diff = (df["oil_production"] - roll6).abs()
    threshold = 0.25 * df["oil_production"]
    pct = df["oil_production"].pct_change().abs()
    df["event_flag"] = ((diff > threshold) | (pct > 0.10)).astype(int)
    df = df.dropna()

    return df

# -------------------------------------------------------
# Loading artefacts
# -------------------------------------------------------
def load_model_and_meta(model_path: Path, meta_path: Path):
    if not model_path.exists():
        raise FileNotFoundError(f"Model file not found: {model_path}")
    if not meta_path.exists():
        raise FileNotFoundError(f"Metadata file not found: {meta_path}")

    logging.info("Loading LSTM-X model from %s", model_path)
    model = tf.keras.models.load_model(model_path)

    logging.info("Loading metadata from %s", meta_path)
    with open(meta_path, "rb") as f:
        meta = pickle.load(f)

    for k in ("features", "target", "lookback", "horizon"):
        if k not in meta:
            raise KeyError(f"Metadata missing key '{k}'")
    return model, meta

def load_scaler(scaler_path: Path) -> MinMaxScaler:
    if not scaler_path.exists():
        raise FileNotFoundError(f"Scaler file not found: {scaler_path}")
    logging.info("Loading scaler from %s", scaler_path)
    return joblib.load(scaler_path)

# -------------------------------------------------------
# Forecast helpers
# -------------------------------------------------------
def build_last_window(df_clean: pd.DataFrame, meta: dict, scaler: MinMaxScaler):
    """
    Build the last lookback window for LSTM-X.

    If some features that were present at training time are missing
    from the current cleaned dataframe, we create them as constant
    columns (zeros) so that the model can still run.

    NOTE: This is a pragmatic workaround and may reduce accuracy.
    """
    feature_names = meta["features"]
    lookback = int(meta["lookback"])

    # Ensure all expected features exist
    missing = [c for c in feature_names if c not in df_clean.columns]
    if missing:
        for col in missing:
            logging.warning(
                "Feature '%s' missing from input; filling with zeros. "
                "Consider adding this macro series to your CSV for better accuracy.",
                col,
            )
            df_clean[col] = 0.0

    # Use exact feature ordering expected by the scaler/model
    df_feat = df_clean[feature_names].copy()

    # Scale using pre-fitted scaler
    scaled_vals = scaler.transform(df_feat)
    scaled_df = pd.DataFrame(scaled_vals, index=df_feat.index,
                             columns=feature_names)

    if len(scaled_df) < lookback:
        raise ValueError(
            f"Not enough rows to build lookback window. "
            f"Have {len(scaled_df)}, need {lookback}."
        )

    hist = scaled_df.iloc[-lookback:].values  # (lookback, n_features)
    X_input = hist[np.newaxis, :, :]          # (1, lookback, n_features)
    last_date = scaled_df.index[-1]
    return X_input, last_date


def forecast_lstm_x(df_clean, model, meta, scaler, steps=None) -> pd.DataFrame:
    feature_names = meta["features"]
    target_name = meta["target"]
    horizon = int(meta["horizon"])

    if steps is None or steps > horizon:
        steps = horizon

    X_input, last_date = build_last_window(df_clean, meta, scaler)
    y_pred_scaled = model.predict(X_input)[0][:steps]

    n_feat = len(feature_names)
    target_idx = feature_names.index(target_name)
    dummy = np.zeros((steps, n_feat), dtype="float32")
    dummy[:, target_idx] = y_pred_scaled
    inv = scaler.inverse_transform(dummy)[:, target_idx]

    start = last_date + pd.offsets.MonthBegin()
    idx = pd.date_range(start=start, periods=steps, freq="MS")
    return pd.DataFrame({"forecast": inv}, index=idx)

# -------------------------------------------------------
# CLI main
# -------------------------------------------------------
def main(argv=None):
    parser = argparse.ArgumentParser(description="LSTM-X multi-step forecasting script")

    script_dir = Path(__file__).resolve().parent
    artifacts_dir = script_dir / "artifacts_lstm_x_v1"

    parser.add_argument(
        "--file", "-f", required=True,
        help="Path to CSV/XLSX (tall 'date' or wide EconDB format)"
    )
    parser.add_argument(
        "--model", "-m",
        default=str(artifacts_dir / "lstm_x_model.keras"),
        help="Path to saved LSTM-X model"
    )
    parser.add_argument(
        "--meta", "-t",
        default=str(artifacts_dir / "lstm_x_model_metadata.pkl"),
        help="Path to metadata pickle"
    )
    parser.add_argument(
        "--scaler", "-s",
        default=str(artifacts_dir / "lstm_x_scaler.pkl"),
        help="Path to scaler pickle"
    )
    parser.add_argument(
        "--out", "-o",
        default="lstm_x_forecast.csv",
        help="Output CSV filename"
    )
    parser.add_argument(
        "--plot", "-p",
        default=None,
        help="Optional PNG plot filename"
    )
    parser.add_argument(
        "--steps", type=int, default=None,
        help="Forecast horizon in months (<= model horizon)"
    )

    args = parser.parse_args(argv)

    file_path = Path(args.file)
    model_path = Path(args.model)
    meta_path = Path(args.meta)
    scaler_path = Path(args.scaler)
    out_path = Path(args.out)
    plot_path = Path(args.plot) if args.plot else None

    try:
        logging.info("Reading input file: %s", file_path)
        if file_path.suffix.lower() in (".xlsx", ".xls"):
            df_raw = pd.read_excel(file_path)
        else:
            df_raw = pd.read_csv(file_path)

        logging.info("Cleaning & preparing dataset...")
        df_clean = clean_and_prepare(df_raw)

        logging.info("Loading model + metadata + scaler...")
        model, meta = load_model_and_meta(model_path, meta_path)
        scaler = load_scaler(scaler_path)

        logging.info("Running LSTM-X forecast...")
        fc = forecast_lstm_x(df_clean, model, meta, scaler, steps=args.steps)

        fc.to_csv(out_path, index=True)
        logging.info("Forecast saved to %s", out_path)

        if plot_path and plt is not None:
            logging.info("Saving plot to %s", plot_path)
            plt.figure(figsize=(10, 5))
            hist = df_clean["oil_production"].iloc[-36:]
            plt.plot(hist.index, hist.values, label="history")
            plt.plot(fc.index, fc["forecast"], marker="o", label="LSTM-X forecast")
            plt.legend()
            plt.grid(True)
            plt.tight_layout()
            plt.savefig(plot_path)
            plt.close()

        logging.info("LSTM-X forecasting finished successfully.")
        return 0

    except Exception:
        logging.exception("LSTM-X forecasting failed.")
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
