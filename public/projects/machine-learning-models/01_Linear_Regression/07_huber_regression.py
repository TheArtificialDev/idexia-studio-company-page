"""
Huber Regression
================
A robust regression method that is less sensitive to outliers than OLS.
Uses Huber loss: quadratic for small residuals, linear for large ones.

Algorithm: Huber loss minimization with L2 penalty.
Use when:  Your data contains outliers.
Pros:      Robust to outliers; combines benefits of L1 and L2 loss.
Cons:      Requires tuning epsilon parameter.
"""

import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from sklearn.datasets import fetch_california_housing
from sklearn.model_selection import train_test_split
from sklearn.linear_model import HuberRegressor, LinearRegression
from sklearn.preprocessing import StandardScaler
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score

data = fetch_california_housing()
X, y = data.data, data.target

print("=" * 60)
print("HUBER REGRESSION (ROBUST TO OUTLIERS)")
print("=" * 60)

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
scaler = StandardScaler()
X_train_s = scaler.fit_transform(X_train)
X_test_s = scaler.transform(X_test)

# Train both OLS and Huber for comparison
ols = LinearRegression().fit(X_train_s, y_train)
huber = HuberRegressor(epsilon=1.35, max_iter=1000).fit(X_train_s, y_train)

y_pred_ols = ols.predict(X_test_s)
y_pred_huber = huber.predict(X_test_s)

print(f"\n{'Metric':<8} {'OLS':>10} {'Huber':>10}")
print("-" * 30)
for name, func in [("MAE", mean_absolute_error), ("MSE", mean_squared_error)]:
    v1 = func(y_test, y_pred_ols)
    v2 = func(y_test, y_pred_huber)
    print(f"{name:<8} {v1:>10.4f} {v2:>10.4f}")

r2_ols = r2_score(y_test, y_pred_ols)
r2_huber = r2_score(y_test, y_pred_huber)
print(f"{'R2':<8} {r2_ols:>10.4f} {r2_huber:>10.4f}")

fig, axes = plt.subplots(1, 2, figsize=(14, 5))

residuals_ols = y_test - y_pred_ols
residuals_huber = y_test - y_pred_huber

axes[0].hist(residuals_ols, bins=50, alpha=0.6, label="OLS", color="blue")
axes[0].hist(residuals_huber, bins=50, alpha=0.6, label="Huber", color="orange")
axes[0].set_xlabel("Residual")
axes[0].set_ylabel("Frequency")
axes[0].set_title("Residual Distribution: OLS vs Huber")
axes[0].legend()

axes[1].scatter(y_test, y_pred_huber, alpha=0.3, s=10)
axes[1].plot([y_test.min(), y_test.max()], [y_test.min(), y_test.max()], "r--", lw=2)
axes[1].set_xlabel("Actual")
axes[1].set_ylabel("Predicted")
axes[1].set_title(f"Huber Regression (R2={r2_huber:.4f})")

plt.tight_layout()
plt.savefig("01_Linear_Regression/huber_regression_plot.png", dpi=150)
plt.close()

print(f"\n--- Key Takeaways ---")
print(f"- Huber regression downweights the influence of outliers.")
print(f"- {huber.outliers_.sum()} samples flagged as outliers ({huber.outliers_.mean()*100:.1f}%).")
print(f"- Similar R2 to OLS but more robust in real-world noisy data.")
