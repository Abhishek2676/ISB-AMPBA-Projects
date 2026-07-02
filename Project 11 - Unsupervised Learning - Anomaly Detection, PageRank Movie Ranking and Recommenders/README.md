# Unsupervised Learning — Anomaly Detection, PageRank Ranking, and Recommenders

**Term:** Term 2 · **Subject:** Machine Learning - Unsupervised Learning 2

## Situation / Objective
Three unsupervised-learning problems in one group assignment: detecting anomalous days in stock returns, ranking movies within a genre using graph-based methods, and building a recommender.

## Task
- Detect anomalous trading days from daily/excess stock returns.
- Rank movies within specific genres (Action, Comedy, Drama) by influence using a PageRank-style algorithm over user co-watch behavior.
- Build a basket/item recommendation approach.

## Actions
- Collected stock price data, computed daily and excess returns, and flagged statistically anomalous dates.
- Built genre-specific co-watch transition graphs on the MovieLens dataset (filtering to movies with ≥30 ratings and avg rating ≥3.0, users who liked ≥5 genre movies) and ran PageRank to surface influential movies per genre.
- Implemented a recommendation model using association/collaborative-filtering style logic.

## Results / Summary
A working anomaly-detection flag list for stock returns, genre-specific movie influence rankings via PageRank, and a functioning recommender — three distinct unsupervised techniques applied to three different problem shapes.

## Repository contents
- `Submission/stock_return_anomaly_detection.ipynb` — stock return anomaly detection.
- `Submission/pagerank_genre_movie_ranking.ipynb` — PageRank genre-based movie ranking.
- `Submission/basket_item_recommender.ipynb` — recommender system.

