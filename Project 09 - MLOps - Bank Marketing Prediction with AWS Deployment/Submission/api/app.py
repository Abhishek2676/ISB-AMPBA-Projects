# api/app.py
"""
Flask REST API – Bank-Marketing Term-Deposit Prediction
------------------------------------------------------
POST /predict
-------------
JSON payload → probability & class label
"""
import joblib
import pandas as pd
from flask import Flask, request, jsonify

# ── load pipeline artefact ────────────────────────────────────────────────────
MODEL = joblib.load("models/bank_pre_call_logreg.joblib")

app = Flask(__name__)

@app.route("/health", methods=["GET"])
def health():
    return {"status": "ok"}, 200


@app.route("/predict", methods=["POST"])
def predict():
    data = request.get_json(force=True)
    if not isinstance(data, dict):
        return jsonify(error="Payload must be a JSON object"), 400

    X = pd.DataFrame([data])
    proba_yes = MODEL.predict_proba(X)[0, 1]
    label     = int(proba_yes >= 0.5)
    return jsonify(probability_yes=round(float(proba_yes), 4), prediction=label)


if __name__ == "__main__":               # dev-only; use gunicorn in Docker
    app.run(host="0.0.0.0", port=8000, debug=True)
