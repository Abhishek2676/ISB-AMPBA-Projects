from flask import Flask, request, jsonify
import pickle
import pandas as pd
import numpy as np

app = Flask(__name__)

MODEL_PATH = "sarimax_final_model.pkl"

# ------------------ Loading SARIMAX model ------------------ #

with open(MODEL_PATH, "rb") as f:
    sarimax_model = pickle.load(f)

print("Loaded model:", type(sarimax_model))


def build_future_exog_last_18(model, steps):
    """
    Use last 18 rows of training exog and repeat them
    to generate future exogenous data for 'steps' periods.
    """
    exog = model.model.exog
    if exog is None:
        return None  # No exog used in the model

    LAST_N = 18
    last_block = exog[-LAST_N:]

    repeats = int(np.ceil(steps / LAST_N))
    exog_future = np.tile(last_block, (repeats, 1))[:steps]

    return exog_future


def get_last_date_and_freq():
    try:
        idx = sarimax_model.model.data.row_labels
    except Exception:
        idx = None

    if isinstance(idx, (pd.DatetimeIndex, pd.PeriodIndex)) and len(idx) > 0:
        last = idx[-1]
        if isinstance(last, pd.Period):
            last = last.to_timestamp()

        freq = idx.freqstr
        if freq is None:
            freq = pd.infer_freq(idx)

        if freq is None:
            freq = "M"

        return pd.to_datetime(last), freq

    last_date_manual = pd.to_datetime("2024-06-01")
    freq_manual = "M"                         
    return last_date_manual, freq_manual


def make_forecast(steps):
    """
    Generate forecast with last-18-exog block method
    """
    exog_future = build_future_exog_last_18(sarimax_model, steps)

    if exog_future is None:
        res = sarimax_model.get_forecast(steps=steps)
    else:
        res = sarimax_model.get_forecast(steps=steps, exog=exog_future)

    forecast = res.predicted_mean
    conf_int = res.conf_int()

    last_date, freq = get_last_date_and_freq()

    future_dates = pd.date_range(
        start=last_date + pd.tseries.frequencies.to_offset(freq),
        periods=steps,
        freq=freq
    )

    df = pd.DataFrame({
        "date": future_dates.astype(str),
        "forecast": forecast.values,
        "lower_ci": conf_int.iloc[:, 0].values,
        "upper_ci": conf_int.iloc[:, 1].values,
    })

    return df.to_dict(orient="records")


# ------------------ Routes definition ------------------ #

@app.route("/")
def home():
    return jsonify({
        "message": "SARIMAX Forecast API is running",
        "endpoints": {
            "/forecast?steps=N": "N-step forecast (default 24)",
            "/forecast/short": "6-step forecast",
            "/forecast/long": "24-step forecast"
        }
    })


@app.route("/forecast", methods=["GET"])
def forecast_generic():
    try:
        steps = int(request.args.get("steps", 24))
        if steps <= 0:
            return jsonify({"error": "steps must be positive"}), 400

        results = make_forecast(steps)
        return jsonify({"steps": steps, "results": results})
    except Exception as e:
        return jsonify({"error": str(e)}), 500


@app.route("/forecast/short", methods=["GET"])
def forecast_short():
    try:
        steps = 6
        results = make_forecast(steps)
        return jsonify({"horizon": "short", "steps": steps, "results": results})
    except Exception as e:
        return jsonify({"error": str(e)}), 500


@app.route("/forecast/long", methods=["GET"])
def forecast_long():
    try:
        steps = 24
        results = make_forecast(steps)
        return jsonify({"horizon": "long", "steps": steps, "results": results})
    except Exception as e:
        return jsonify({"error": str(e)}), 500


# ------------------ Main method ------------------ #

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
