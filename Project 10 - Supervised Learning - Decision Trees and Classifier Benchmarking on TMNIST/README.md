# Supervised Learning — Decision Trees and Classifier Benchmarking

**Term:** Term 2 · **Subject:** Machine Learning - Supervised Learning 1

## Situation / Objective
Two supervised-learning exercises: a from-scratch decision tree parameter sweep on a mushroom edibility dataset, and a broader classifier comparison on the TMNIST character dataset.

## Task
- Implement a custom decision tree (information-gain based) and sweep its hyperparameters (min size, purity threshold) to find the accuracy-optimal configuration.
- On TMNIST, compare PCA vs. Fisher/LDA projections and benchmark multiple classifiers.

## Actions
- Trained the custom decision tree across a grid of (min_size, purity_threshold) pairs on a stratified 70/30 split of the mushroom data, tracking train/test accuracy for each combination.
- On TMNIST, visualized PCA vs. Fisher discriminant projections (Fisher gave visibly better class separation) and benchmarked classifiers as part of the parameter study.

## Results / Summary
Identified the decision-tree hyperparameter combination that best balances train/test accuracy, and showed empirically that Fisher/LDA projections separate TMNIST character classes more cleanly than PCA.

## Repository contents
- `Submission/mushroom_decision_tree_param_sweep.ipynb` — mushroom dataset parameter sweep.
- `Submission/tmnist_pca_vs_fisher_projection.ipynb` — TMNIST PCA vs. Fisher analysis.

