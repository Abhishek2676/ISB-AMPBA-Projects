# Statistical Analysis 2 — Wage, IQ and Education Regression

**Term:** Term 2 · **Subject:** Statistical Analysis 2

## Situation / Objective
Classic econometrics exercise: quantify how IQ and education separately and jointly relate to wages, and verify the theoretical relationship between simple and multiple regression coefficients.

## Task
- Reproduce descriptive statistics, correlation, and visualizations for the wage/IQ/education dataset.
- Fit simple and multiple OLS regressions and check for omitted-variable bias between them.

## Actions
- Ran descriptive stats and visualized the wage-IQ relationship (`wage_iq_scatter.png`).
- Fit a simple regression of wage on IQ, then a multiple regression adding education, and derived the omitted-variable-bias relationship between the two sets of coefficients analytically to confirm the theory held in this data.

## Results / Summary
Confirmed that both IQ and education have statistically significant, independent effects on wages, and verified the OVB relationship between the simple and multiple regression coefficients matched theory.

## Repository contents
- `Submission/wage_iq_education_regression.ipynb` — full regression workflow.
- `Submission/wage_iq_scatter.png` — key visualization.

