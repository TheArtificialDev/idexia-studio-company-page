# 01 — Linear Regression Models

This directory contains implementations of **7 linear regression algorithms**, all trained on the **California Housing** dataset from scikit-learn.

## Models

| # | Script | Algorithm | Key Idea |
|---|--------|-----------|----------|
| 01 | `01_simple_linear_regression.py` | Simple Linear Regression | Single feature, OLS fit |
| 02 | `02_multiple_linear_regression.py` | Multiple Linear Regression | All features, OLS fit |
| 03 | `03_ridge_regression.py` | Ridge Regression | L2 regularization |
| 04 | `04_lasso_regression.py` | Lasso Regression | L1 regularization (feature selection) |
| 05 | `05_elastic_net.py` | Elastic Net | Combined L1 + L2 regularization |
| 06 | `06_bayesian_ridge.py` | Bayesian Ridge | Probabilistic regression with priors |
| 07 | `07_huber_regression.py` | Huber Regression | Robust to outliers |

## Dataset
- **California Housing** — 20,640 samples, 8 features, target = median house value

## Metrics
All scripts report: **MAE**, **MSE**, **RMSE**, **R² Score**
