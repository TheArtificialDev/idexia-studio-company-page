"""
Bagging Regressor
=================
Bagging applied to regression. Averages predictions from multiple
regression trees, each trained on bootstrap samples.
"""

import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from sklearn.datasets import fetch_california_housing
from sklearn.model_selection import train_test_split
from sklearn.ensemble import BaggingRegressor
from sklearn.tree import DecisionTreeRegressor
from sklearn.metrics import r2_score, mean_absolute_error

data = fetch_california_housing()
X, y = data.data, data.target

print("=" * 60)
print("BAGGING REGRESSOR")
print("=" * 60)

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

single = DecisionTreeRegressor(random_state=42).fit(X_train, y_train)
bagging = BaggingRegressor(estimator=DecisionTreeRegressor(), n_estimators=100,
                           random_state=42, oob_score=True).fit(X_train, y_train)

r2_single = r2_score(y_test, single.predict(X_test))
r2_bagging = r2_score(y_test, bagging.predict(X_test))
y_pred = bagging.predict(X_test)

print(f"\nSingle Tree R2: {r2_single:.4f}")
print(f"Bagging R2:     {r2_bagging:.4f}")
print(f"OOB Score:      {bagging.oob_score_:.4f}")

fig, axes = plt.subplots(1, 2, figsize=(14, 5))
axes[0].bar(["Single Tree", "Bagging"], [r2_single, r2_bagging], color=["#FF5722", "#4CAF50"])
axes[0].set_ylabel("R2 Score")
axes[0].set_title("Single Tree vs Bagging Regressor")

axes[1].scatter(y_test, y_pred, alpha=0.3, s=10)
axes[1].plot([0, 5], [0, 5], "r--", lw=2)
axes[1].set_xlabel("Actual")
axes[1].set_ylabel("Predicted")
axes[1].set_title(f"Bagging Regressor (R2={r2_bagging:.3f})")

plt.tight_layout()
plt.savefig("05_Ensemble_Bagging/bagging_regressor_plot.png", dpi=150)
plt.close()

print(f"\n--- Key Takeaways ---")
print(f"- Bagging improved R2: {r2_single:.4f} -> {r2_bagging:.4f}")
