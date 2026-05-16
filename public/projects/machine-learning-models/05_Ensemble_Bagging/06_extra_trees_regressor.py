"""
Extra Trees Regressor
=====================
Regression variant of Extremely Randomized Trees. Random splits
for even faster training with competitive accuracy.
"""

import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from sklearn.datasets import fetch_california_housing
from sklearn.model_selection import train_test_split
from sklearn.ensemble import ExtraTreesRegressor, RandomForestRegressor
from sklearn.metrics import r2_score, mean_absolute_error

data = fetch_california_housing()
X, y = data.data, data.target

print("=" * 60)
print("EXTRA TREES REGRESSOR")
print("=" * 60)

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

rf = RandomForestRegressor(n_estimators=200, random_state=42).fit(X_train, y_train)
et = ExtraTreesRegressor(n_estimators=200, random_state=42).fit(X_train, y_train)

r2_rf = r2_score(y_test, rf.predict(X_test))
r2_et = r2_score(y_test, et.predict(X_test))
y_pred = et.predict(X_test)

print(f"\nRandom Forest R2: {r2_rf:.4f}")
print(f"Extra Trees R2:   {r2_et:.4f}")

fig, axes = plt.subplots(1, 2, figsize=(14, 5))

axes[0].bar(["Random Forest", "Extra Trees"], [r2_rf, r2_et], color=["#2196F3", "#9C27B0"])
axes[0].set_ylabel("R2 Score")
axes[0].set_title("RF vs Extra Trees Regressor")

axes[1].scatter(y_test, y_pred, alpha=0.3, s=10)
axes[1].plot([0, 5], [0, 5], "r--", lw=2)
axes[1].set_xlabel("Actual")
axes[1].set_ylabel("Predicted")
axes[1].set_title(f"Extra Trees Regressor (R2={r2_et:.3f})")

plt.tight_layout()
plt.savefig("05_Ensemble_Bagging/extra_trees_regressor_plot.png", dpi=150)
plt.close()

print(f"\n--- Key Takeaways ---")
print(f"- Extra Trees randomizes splits for speed while maintaining quality.")
