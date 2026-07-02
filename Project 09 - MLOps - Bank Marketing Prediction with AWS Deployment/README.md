# MLOps — Bank Marketing Prediction, Containerized and Deployed on AWS

**Term:** Term 2 · **Subject:** Contemporary Topics 1

## Situation / Objective
A bank wants to improve outbound call-campaign efficiency by targeting only the clients likely to subscribe to a term deposit, rather than calling the full list.

## Task
- Build and evaluate a model to predict term-deposit subscription from client and campaign features.
- Package the model as a containerized API and deploy it so predictions can be served outside a notebook.

## Actions
- Followed the CRISP-ML(Q) process: business understanding, EDA, preprocessing, modeling, and evaluation on the UCI bank-marketing dataset.
- Trained and evaluated a logistic regression model (see `roc_curve.png`, `correlation_heatmap.png`, `pca_scree.png` for the diagnostic trail).
- Wrapped the trained model in a FastAPI service, containerized it with Docker/Docker Compose, pushed the image to AWS ECR, and served it from an EC2 instance.

## Results / Summary
A working, containerized prediction API deployed on AWS, with the full model-development trail (EDA, feature engineering, evaluation plots) preserved alongside the deployment code.

## Repository contents
- `Submission/Bank_marketing_EDA_model.ipynb` — EDA and model development.
- `Submission/app.py`, `api/app.py`, `Dockerfile`, `docker-compose.yaml`, `requirements.txt` — service and deployment.
- `Submission/models/` — serialized model artifacts.
- `Submission/plots/` — EDA and deployment screenshots.
- `Submission/README.md` — Sam's own step-by-step AWS EC2/ECR/IAM deployment guide (kept as-is).

> **Note:** An AWS EC2 public IP address that appeared in the original README/app.py has been redacted — the instance is assumed retired, but rotate/terminate it if it's still live.

