"""
Bayesian Ridge Regression
=========================
A probabilistic approach to linear regression that places priors on
the coefficients and noise, estimating their distributions rather than
point estimates.

Algorithm: Bayesian inference with Gaussian priors on weights.
Use when:  You want uncertainty estimates on predictions.
Pros:      Automatic regularization; provides confidence intervals.
Cons:      Computationally heavier than OLS; still linear.
"""

import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from sklearn.datasets import fetch_california_housing
from sklearn.model_selection import train_test_split
from sklearn.linear_model import BayesianRidge
from sklearn.preprocessing import StandardScaler
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score

data = fetch_california_housing()
X, y = data.data, data.target
feature_names = data.feature_names

print("=" * 60)
print("BAYESIAN RIDGE REGRESSION")
print("=" * 60)

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
scaler = StandardScaler()
X_train_s = scaler.fit_transform(X_train)
X_test_s = scaler.transform(X_test)

model = BayesianRidge()
model.fit(X_train_s, y_train)

y_pred, y_std = model.predict(X_test_s, return_std=True)

mae = mean_absolute_error(y_test, y_pred)
mse = mean_squared_error(y_test, y_pred)
rmse = np.sqrt(mse)
r2 = r2_score(y_test, y_pred)

print(f"\n--- Evaluation Metrics ---")
print(f"MAE:  {mae:.4f}")
print(f"MSE:  {mse:.4f}")
print(f"RMSE: {rmse:.4f}")
print(f"R2:   {r2:.4f}")
print(f"\nEstimated alpha (noise precision): {model.alpha_:.4f}")
print(f"Estimated lambda (weight precision): {model.lambda_:.4f}")

fig, axes = plt.subplots(1, 2, figsize=(14, 5))

idx = np.argsort(y_test)[:200]
axes[0].errorbar(range(len(idx)), y_pred[idx], yerr=2*y_std[idx], fmt=".", alpha=0.5, markersize=3, label="Pred +/- 2*std")
axes[0].scatter(range(len(idx)), y_test[idx], s=5, color="red", label="Actual")
axes[0].set_xlabel("Sample Index (sorted by actual)")
axes[0].set_ylabel("House Value")
axes[0].set_title("Bayesian Ridge — Predictions with Uncertainty")
axes[0].legend()

axes[1].scatter(y_pred, y_std, alpha=0.3, s=10)
axes[1].set_xlabel("Predicted Value")
axes[1].set_ylabel("Prediction Std Dev")
axes[1].set_title("Uncertainty vs Prediction Magnitude")

plt.tight_layout()
plt.savefig("01_Linear_Regression/bayesian_ridge_plot.png", dpi=150)
plt.close()

print(f"\n--- Key Takeaways ---")
print(f"- Bayesian Ridge provides uncertainty estimates for each prediction.")
print(f"- Mean prediction std: {y_std.mean():.4f}")
print(f"- R2={r2:.4f} — performance similar to OLS/Ridge with added uncertainty info.")
