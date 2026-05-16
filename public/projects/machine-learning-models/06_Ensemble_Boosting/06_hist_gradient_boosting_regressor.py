"""
HistGradientBoosting Regressor
===============================
Histogram-based gradient boosting for regression. Significantly
faster than standard GBR on large datasets.
"""

import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from sklearn.datasets import fetch_california_housing
from sklearn.model_selection import train_test_split
from sklearn.ensemble import HistGradientBoostingRegressor
from sklearn.metrics import r2_score, mean_absolute_error

data = fetch_california_housing()
X, y = data.data, data.target

print("=" * 60)
print("HIST GRADIENT BOOSTING REGRESSOR")
print("=" * 60)

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

model = HistGradientBoostingRegressor(max_iter=300, learning_rate=0.1,
                                       max_depth=6, random_state=42,
                                       early_stopping=True, validation_fraction=0.1)
model.fit(X_train, y_train)
y_pred = model.predict(X_test)

r2 = r2_score(y_test, y_pred)
mae = mean_absolute_error(y_test, y_pred)
print(f"\nR2:  {r2:.4f}")
print(f"MAE: {mae:.4f}")

fig, axes = plt.subplots(1, 2, figsize=(14, 5))
axes[0].scatter(y_test, y_pred, alpha=0.3, s=10)
axes[0].plot([0, 5], [0, 5], "r--", lw=2)
axes[0].set_xlabel("Actual")
axes[0].set_ylabel("Predicted")
axes[0].set_title(f"HistGBR (R2={r2:.3f})")

residuals = y_test - y_pred
axes[1].hist(residuals, bins=50, edgecolor="black", alpha=0.7)
axes[1].set_xlabel("Residual")
axes[1].set_title("Residual Distribution")

plt.tight_layout()
plt.savefig("06_Ensemble_Boosting/hist_gb_regressor_plot.png", dpi=150)
plt.close()

print(f"\n--- Key Takeaways ---")
print(f"- HistGBR: Fast training with competitive R2={r2:.4f}")
