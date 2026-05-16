"""
Stacking Regressor
==================
A meta-regressor that learns how to combine base model predictions.
"""

import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from sklearn.datasets import fetch_california_housing
from sklearn.model_selection import train_test_split
from sklearn.ensemble import (StackingRegressor, RandomForestRegressor,
                              GradientBoostingRegressor)
from sklearn.linear_model import Ridge, LinearRegression
from sklearn.preprocessing import StandardScaler
from sklearn.pipeline import make_pipeline
from sklearn.metrics import r2_score

data = fetch_california_housing()
X, y = data.data, data.target

print("=" * 60)
print("STACKING REGRESSOR")
print("=" * 60)

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

base = [
    ("ridge", make_pipeline(StandardScaler(), Ridge())),
    ("rf", RandomForestRegressor(n_estimators=100, random_state=42)),
    ("gb", GradientBoostingRegressor(n_estimators=100, random_state=42)),
]

stacking = StackingRegressor(estimators=base, final_estimator=LinearRegression(), cv=5)
stacking.fit(X_train, y_train)
y_pred = stacking.predict(X_test)
r2_stack = r2_score(y_test, y_pred)

results = {}
for name, est in base:
    est.fit(X_train, y_train)
    results[name] = r2_score(y_test, est.predict(X_test))
results["Stacking"] = r2_stack

print(f"\nResults:")
for name, r2 in results.items():
    print(f"  {name:<10}: R2={r2:.4f}")

fig, axes = plt.subplots(1, 2, figsize=(14, 5))

colors = ["#90CAF9"]*len(base) + ["#E91E63"]
axes[0].bar(list(results.keys()), list(results.values()), color=colors)
axes[0].set_ylabel("R2 Score")
axes[0].set_title("Base Models vs Stacking Regressor")

axes[1].scatter(y_test, y_pred, alpha=0.3, s=10)
axes[1].plot([0, 5], [0, 5], "r--", lw=2)
axes[1].set_xlabel("Actual")
axes[1].set_ylabel("Predicted")
axes[1].set_title(f"Stacking (R2={r2_stack:.3f})")

plt.tight_layout()
plt.savefig("07_Ensemble_Stacking_Voting/stacking_regressor_plot.png", dpi=150)
plt.close()

print(f"\n--- Key Takeaways ---")
print(f"- Stacking learns optimal model combination via a meta-regressor.")
