# Data Collection & Pre-Processing — API-based Profile Generation

**Term:** Foundation Term · **Subject:** Data Collection and Pre-Processing

## Situation / Objective
Most real-world analytics work starts with data that doesn't exist in a tidy file yet. The task was to source data live from a public API rather than a static CSV, and prepare it for analysis.

## Task
- Pull 5,000 synthetic user profiles from a public REST API and load them into a dataframe.
- Engineer a derived field (current age) from the raw response.
- Validate the pipeline end-to-end (connection, response codes, parsing).

## Actions
- Called the Random Data API (`random-data-api.com/api/v2/users`) in a loop to collect 5,000 profiles.
- Verified successful transfer via HTTP 200 checks before parsing.
- Parsed the JSON responses into a pandas dataframe and engineered a `current_age` column from date of birth.

## Results / Summary
Produced a clean, 5,000-row analysis-ready dataframe built entirely from a live API call — a small but complete example of an API-driven data collection and pre-processing pipeline.

## Repository contents
- `api_data_collection_profile_generation.ipynb` — the API call, parsing and feature engineering.

