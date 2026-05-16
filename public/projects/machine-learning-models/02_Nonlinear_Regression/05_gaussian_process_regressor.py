"""
Gaussian Process Regressor
==========================
A non-parametric Bayesian approach that defines a distribution over
functions, providing both predictions and uncertainty estimates.

Use when:  Small datasets; need uncertainty; smooth target functions.
Pros:      Uncertainty quantification; flexible via kernel choice.
Cons:      O(n^3) complexity; doesn't scale to large datasets.
"""

import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from sklearn.datasets import load_diabetes
from sklearn.model_selection import train_test_split
from sklearn.gaussian_process import GaussianProcessRegressor
from sklearn.gaussian_process.kernels import RBF, ConstantKernel, Matern
from sklearn.preprocessing import StandardScaler
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score

data = load_diabetes()
X, y = data.data, data.target

print("=" * 60)
print("GAUSSIAN PROCESS REGRESSOR")
print("=" * 60)

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
scaler = StandardScaler()
X_train_s = scaler.fit_transform(X_train)
X_test_s = scaler.transform(X_test)

kernel = ConstantKernel(1.0) * RBF(length_scale=1.0)
model = GaussianProcessRegressor(kernel=kernel, n_restarts_optimizer=5, random_state=42)
model.fit(X_train_s, y_train)

y_pred, y_std = model.predict(X_test_s, return_std=True)

mae = mean_absolute_error(y_test, y_pred)
rmse = np.sqrt(mean_squared_error(y_test, y_pred))
r2 = r2_score(y_test, y_pred)

print(f"\nOptimized kernel: {model.kernel_}")
print(f"Log-marginal-likelihood: {model.log_marginal_likelihood_value_:.4f}")
print(f"\nMAE:  {mae:.4f}")
print(f"RMSE: {rmse:.4f}")
print(f"R2:   {r2:.4f}")

fig, axes = plt.subplots(1, 2, figsize=(14, 5))

sort_idx = y_test.argsort()
axes[0].fill_between(range(len(sort_idx)),
                     y_pred[sort_idx] - 2*y_std[sort_idx],
                     y_pred[sort_idx] + 2*y_std[sort_idx],
                     alpha=0.3, label="95% CI")
axes[0].plot(range(len(sort_idx)), y_pred[sort_idx], "b-", label="Predicted")
axes[0].scatter(range(len(sort_idx)), y_test[sort_idx], s=10, color="red", label="Actual")
axes[0].set_xlabel("Sample (sorted)")
axes[0].set_ylabel("Target Value")
axes[0].set_title("GP Predictions with Uncertainty")
axes[0].legend()

axes[1].scatter(y_pred, y_std, alpha=0.5, s=20)
axes[1].set_xlabel("Predicted Value")
axes[1].set_ylabel("Prediction Uncertainty (Std)")
axes[1].set_title("Uncertainty Analysis")

plt.tight_layout()
plt.savefig("02_Nonlinear_Regression/gaussian_process_plot.png", dpi=150)
plt.close()

print(f"\n--- Key Takeaways ---")
print(f"- GP provides built-in uncertainty estimates for every prediction.")
print(f"- Mean uncertainty: {y_std.mean():.4f}")
print(f"- Best for small datasets due to O(n^3) scaling.")
