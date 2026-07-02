# Statistical Analysis 1 — EDA and Data Cleaning

**Term:** Term 1 · **Subject:** Statistical Analysis 1

## Situation / Objective
A real dataset with visible data-quality problems (heavy skew, extreme outliers) that made standard visualizations unreadable — the assignment was to diagnose and work around this before any analysis could be trusted.

## Task
- Explore the raw data and characterize its quality issues.
- Apply appropriate transformations so the data becomes usable for analysis.

## Actions
- Diagnosed skewness and outliers using summary statistics and boxplots (the standard boxplot was unreadable due to extreme values).
- Applied a log(1+x) transform to make the distribution readable without discarding zero-valued observations.
- Documented the cleaning decisions alongside the resulting analysis.

## Results / Summary
A cleaned, well-characterized dataset with a readable log-transformed view of the distribution, and a written summary of the data-quality issues found.

## Repository contents
- `Assignment Solutions/Assignment Solutions/eda_data_cleaning_log_transform.ipynb`

