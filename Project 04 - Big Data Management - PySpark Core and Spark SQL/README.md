# Big Data Management — PySpark Core and Spark SQL

**Term:** Term 1 · **Subject:** Big Data Mgmt

## Situation / Objective
Assignment to demonstrate distributed data processing at scale using Apache Spark, contrasting low-level RDD operations with declarative Spark SQL.

## Task
- Using Spark Core (no Spark SQL): count unique locations per product, products bought by each user, and total spend per user per product.
- Using Spark SQL on an Olympics dataset: medals won by country per sport, India's medal count per Games, and the top-3 medal-winning countries.
- Separately, explore a movie recommender using the MovieLens 100k dataset.

## Actions
- Implemented the Q1/Q2 logic with Spark Core RDD transformations (map/reduce-style aggregation) over the users/transactions data.
- Wrote Spark SQL queries against the Olympics dataset for Q3.
- Built a collaborative-filtering movie recommendation exploration on MovieLens 100k as a follow-on exercise.

## Results / Summary
Working PySpark solutions for all three questions, plus a short recommender-systems exploration summarized in a companion slide deck.

## Repository contents
- `Final/pyspark_core_rdd_transactions_analysis.ipynb` — RDD-based solutions (Q1/Q2).
- `Final/pyspark_sql_olympics_medal_analysis.py` — Spark SQL solution (Q3).
- `MovieRecommendations.py` — recommender exploration.

> **Note:** The MovieLens 100k dataset itself (`ml-100k/`) is not included — download it from grouplens.org/datasets/movielens if you want to re-run the recommender script.

