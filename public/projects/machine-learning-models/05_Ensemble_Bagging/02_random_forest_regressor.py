"""
Random Forest Regressor
========================
Ensemble of decision tree regressors. Each tree trained on bootstrap
sample; final prediction is the average of all trees.

Use when:  General-purpose regression; need robustness.
Pros:      Handles nonlinearity; feature importance; no scaling needed.
Cons:      Can't extrapolate beyond training data range.
"""

import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from sklearn.datasets import fetch_california_housing
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score

data = fetch_california_housing()
X, y = data.data, data.target

print("=" * 60)
print("RANDOM FOREST REGRESSOR")
print("=" * 60)

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

model = RandomForestRegressor(n_estimators=200, random_state=42, oob_score=True)
model.fit(X_train, y_train)
y_pred = model.predict(X_test)

r2 = r2_score(y_test, y_pred)
mae = mean_absolute_error(y_test, y_pred)
rmse = np.sqrt(mean_squared_error(y_test, y_pred))

print(f"\nR2:   {r2:.4f}")
print(f"MAE:  {mae:.4f}")
print(f"RMSE: {rmse:.4f}")
print(f"OOB Score: {model.oob_score_:.4f}")

fig, axes = plt.subplots(1, 2, figsize=(14, 5))

axes[0].scatter(y_test, y_pred, alpha=0.3, s=10)
axes[0].plot([0, 5], [0, 5], "r--", lw=2)
axes[0].set_xlabel("Actual")
axes[0].set_ylabel("Predicted")
axes[0].set_title(f"Random Forest Regressor (R2={r2:.3f})")

importance = model.feature_importances_
sorted_idx = importance.argsort()
axes[1].barh([data.feature_names[i] for i in sorted_idx], importance[sorted_idx], color="#FF9800")
axes[1].set_title("Feature Importance")

plt.tight_layout()
plt.savefig("05_Ensemble_Bagging/random_forest_regressor_plot.png", dpi=150)
plt.close()

print(f"\n--- Key Takeaways ---")
print(f"- RF Regressor significantly outperforms linear models (R2={r2:.4f}).")
print(f"- Top feature: {data.feature_names[np.argmax(importance)]}")
