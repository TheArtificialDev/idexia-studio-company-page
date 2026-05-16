"""
AdaBoost Regressor
==================
Sequential boosting for regression tasks. Each new estimator focuses
on the residuals (errors) of the previous ensemble.
"""

import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from sklearn.datasets import fetch_california_housing
from sklearn.model_selection import train_test_split
from sklearn.ensemble import AdaBoostRegressor
from sklearn.metrics import r2_score, mean_absolute_error

data = fetch_california_housing()
X, y = data.data, data.target

print("=" * 60)
print("ADABOOST REGRESSOR")
print("=" * 60)

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

model = AdaBoostRegressor(n_estimators=200, learning_rate=0.1, random_state=42)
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
axes[0].set_title(f"AdaBoost Regressor (R2={r2:.3f})")

staged_r2 = [r2_score(y_test, p) for p in model.staged_predict(X_test)]
axes[1].plot(range(1, len(staged_r2)+1), staged_r2)
axes[1].set_xlabel("Number of Estimators")
axes[1].set_ylabel("R2 Score")
axes[1].set_title("Learning Progress")

plt.tight_layout()
plt.savefig("06_Ensemble_Boosting/adaboost_regressor_plot.png", dpi=150)
plt.close()

print(f"\n--- Key Takeaways ---")
print(f"- AdaBoost Regressor builds up accuracy incrementally.")
