# Elliptic reproduction addendum — 17 December 2026

## Scope and data recovery
The original Elliptic feature archive, class-label CSV, and edge-list CSV were recovered from the user's Library and materialised for this rerun. The feature archive contains 203,769 transaction rows and 165 supplied features plus transaction ID and time step. The experiment's labelled split is train time steps 1–29, validation 30–39, and test 40–49; unknown labels are excluded from supervised fitting and evaluation.

## Verified rerun
The archived Step 8 tabular baseline script was executed against the recovered source data using the archived parameters. Logistic Regression, Random Forest, and HistGradientBoosting all completed. The regenerated precision, recall, F1, ROC-AUC, PR-AUC, test FPR, confusion-matrix counts, and selected validation thresholds match the archived Step 8 results exactly at the stored precision. Fit times naturally differ and are not treated as scientific outputs.

A three-seed Logistic Regression rerun (seeds 42, 43, 44) also completed. Because this estimator is deterministic for the supplied configuration, its three metric rows are identical, as expected. This is not evidence of stochastic robustness for Logistic Regression.

## Not independently reproduced in this execution
The three-seed Random Forest / HistGradientBoosting matched-comparison script did not complete within the execution window. The GraphSAGE-style graph rerun also exceeded the execution window, including a one-seed attempt. Therefore, the archived three-seed graph results and the archived multi-seed matched comparison remain previously generated evidence, not independently reproduced in this pass. No graph metrics are newly claimed here.

## Interpretation and limits
The verified baseline supports the reported single-seed tabular results on this fixed chronological Elliptic split. It does not establish production AML performance, fiat-remittance fraud performance, or generalisation to other institutions or corridors. Elliptic is a Bitcoin transaction-flow benchmark. The graph model remains a GraphSAGE-style full-graph mean-aggregation implementation, not sampled-neighbour canonical GraphSAGE. The manuscript must retain these qualifications.

## Environment
Python 3.13.5; pandas 2.2.3; NumPy 2.3.5; scikit-learn 1.8.0; PyTorch 2.10.0+cpu. Execution was CPU-only. Hardware details were not captured sufficiently for a formal hardware-level reproduction claim.
