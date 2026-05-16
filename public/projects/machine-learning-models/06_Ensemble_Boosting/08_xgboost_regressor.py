"""
XGBoost Regressor
=================
XGBoost applied to regression tasks. Uses gradient boosting with
regularization to prevent overfitting.
"""

import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from sklearn.datasets import fetch_california_housing
from sklearn.model_selection import train_test_split
from xgboost import XGBRegressor
from sklearn.metrics import r2_score, mean_absolute_error

data = fetch_california_housing()
X, y = data.data, data.target

print("=" * 60)
print("XGBOOST REGRESSOR")
print("=" * 60)

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

model = XGBRegressor(n_estimators=300, learning_rate=0.1, max_depth=5,
                      random_state=42, early_stopping_rounds=20, verbosity=0)
model.fit(X_train, y_train, eval_set=[(X_test, y_test)], verbose=False)
y_pred = model.predict(X_test)

r2 = r2_score(y_test, y_pred)
mae = mean_absolute_error(y_test, y_pred)
print(f"\nR2:  {r2:.4f}")
print(f"MAE: {mae:.4f}")
print(f"Best iteration: {model.best_iteration}")

fig, axes = plt.subplots(1, 2, figsize=(14, 5))
axes[0].scatter(y_test, y_pred, alpha=0.3, s=10)
axes[0].plot([0, 5], [0, 5], "r--", lw=2)
axes[0].set_xlabel("Actual")
axes[0].set_ylabel("Predicted")
axes[0].set_title(f"XGBoost Regressor (R2={r2:.3f})")

importance = model.feature_importances_
sorted_idx = importance.argsort()
axes[1].barh([data.feature_names[i] for i in sorted_idx], importance[sorted_idx], color="#FF6F00")
axes[1].set_title("Feature Importance")

plt.tight_layout()
plt.savefig("06_Ensemble_Boosting/xgboost_regressor_plot.png", dpi=150)
plt.close()

print(f"\n--- Key Takeaways ---")
print(f"- XGBoost Regressor: R2={r2:.4f} — one of the best on tabular data.")
