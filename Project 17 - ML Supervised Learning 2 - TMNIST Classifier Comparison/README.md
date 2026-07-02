# ML Supervised Learning 2 — TMNIST Classifier Comparison

**Term:** Term 3 · **Subject:** MLSL 2

## Situation / Objective
Individual assignment benchmarking multiple supervised classifiers — MLP, SVM (linear/polynomial/RBF), Random Forest, and pairwise linear SVM with Fisher-score feature selection — on the TMNIST character dataset (26 capital letters, multiple fonts).

## Task
- Preprocess TMNIST (normalize pixels, stratified 70/30 split) and run EDA on class balance and pixel intensity.
- Benchmark MLP, SVM (three kernels), and Random Forest across architecture/hyperparameter sweeps.
- Build pairwise linear SVMs using Fisher-score-selected top features to improve class separability.

## Actions
- Ran EDA on class balance and pixel-intensity/sparsity to check for data issues before modeling.
- Swept MLP hidden-layer architectures, SVM kernels (linear/poly/RBF), and Random Forest depth/tree-count, tracking accuracy for each configuration.
- Applied Fisher-score feature selection to build more separable pairwise linear SVMs.

## Results / Summary
A structured classifier comparison across MLP, SVM, and Random Forest with consistent preprocessing, showing how each family's accuracy responds to its key hyperparameters — plus a Fisher-score feature-selection approach that improved pairwise SVM separability.

## Repository contents
- `Final Submission/tmnist_classifier_benchmark_mlp_svm_rf.ipynb` — full benchmarking workflow.
- `Output Files/` — EDA and parameter-sweep result plots (mean images, pixel histograms, accuracy-vs-parameter curves for each classifier family).

> **Note:** This is a different, unrelated project from Project 12 despite the similar 'TMNIST' name — it's a separate individual assignment for a different course (MLSL 2 vs. Supervised Learning 1).

