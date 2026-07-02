# Capstone — OpsIntel: AI-Driven IT Operations Platform (Innodatatics)

**Term:** Term 5 · **Subject:** Capstone

## Situation / Objective
Sponsored by Innodatatics: IT operations teams need a way to triage support tickets, predict SLA breaches, forecast asset failures, and optimize procurement — instead of reacting to problems as they surface. The capstone built a four-module AI platform to address this end-to-end, for a five-person team.

## Task
- Build an NLP-based ticket intelligence engine to classify and route incoming tickets.
- Predict SLA breach risk ahead of time so at-risk tickets can be escalated proactively.
- Predict asset failure/maintenance needs (predictive maintenance) from telemetry data.
- Optimize procurement/inventory decisions based on the asset risk output.
- Package all four modules behind a single operations dashboard.

## Actions
- Built an NLP ticket-analytics pipeline (EDA → modeling → engineer-assignment recommendations → dashboard-ready outputs) on the ticket dataset.
- Built an SLA-breach classification model (EDA → feature engineering → model → dashboard outputs).
- Built an asset survival model (EDA → survival prediction → inventory/reorder algorithm) to drive predictive maintenance and procurement timing.
- Built a React (Vite) dashboard — `ops-intel-app` — and a FastAPI backend — `opsintel-api` — to surface all four modules' outputs (tickets, SLA, maintenance, inventory, executive view) behind a login.
- Verified model metrics against notebook outputs throughout rather than taking reported numbers at face value.

## Results / Summary
A working, end-to-end AI operations platform spanning ticket intelligence, SLA governance, predictive maintenance, and procurement optimization, deployed behind a real dashboard UI.

## Repository contents
- `05_Latest_Working_Code/NLP Ticket Analytics & SLA model/` — ticket intelligence and SLA breach modules.
- `05_Latest_Working_Code/Asset Survival Model/` — predictive maintenance and procurement optimization.
- `05_Latest_Working_Code/Dashboard Files/` — `ops-intel-app` (React/Vite frontend) and `opsintel-api` (FastAPI backend).

## A note on data used in this project
The underlying ticket, telemetry, and asset data used to train and evaluate these models came from Innodatatics as the capstone sponsor and is not included in this repo (see repo-level notes on raw data). The employee roster shown in the dashboard (`employees.json`, `Tickets.jsx` — names, roles, departments) is **entirely synthetic data I created** for demo purposes; it does not represent real Innodatatics employees. The per-employee demo login (`firstname2025` password pattern) is likewise a synthetic convention for the prototype, and employee email fields have been left null rather than populated with any address, real or fake.

> **Note:** This project only includes code (notebooks, Python, React/JS) — the project charter, architecture docs, and reports that accompanied this capstone in coursework were left out, since they're write-ups rather than code. A hardcoded password that was present in `opsintel-api/main.py` has been redacted (rotate it wherever it's actually used). `node_modules/` and cached data pickles were excluded.
