"""
Voting Regressor
================
Averages predictions from multiple different regressors.
"""

import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from sklearn.datasets import fetch_california_housing
from sklearn.model_selection import train_test_split
from sklearn.ensemble import VotingRegressor, RandomForestRegressor, GradientBoostingRegressor
from sklearn.linear_model import Ridge
from sklearn.preprocessing import StandardScaler
from sklearn.pipeline import make_pipeline
from sklearn.metrics import r2_score

data = fetch_california_housing()
X, y = data.data, data.target

print("=" * 60)
print("VOTING REGRESSOR")
print("=" * 60)

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

estimators = [
    ("ridge", make_pipeline(StandardScaler(), Ridge())),
    ("rf", RandomForestRegressor(n_estimators=100, random_state=42)),
    ("gb", GradientBoostingRegressor(n_estimators=100, random_state=42)),
]

results = {}
for name, est in estimators:
    est.fit(X_train, y_train)
    r2 = r2_score(y_test, est.predict(X_test))
    results[name] = r2
    print(f"  {name:<6}: R2={r2:.4f}")

voting = VotingRegressor(estimators=estimators)
voting.fit(X_train, y_train)
y_pred = voting.predict(X_test)
r2_vote = r2_score(y_test, y_pred)
results["Voting"] = r2_vote
print(f"\n  Voting: R2={r2_vote:.4f}")

fig, axes = plt.subplots(1, 2, figsize=(14, 5))

colors = ["#90CAF9"]*len(estimators) + ["#4CAF50"]
axes[0].bar(list(results.keys()), list(results.values()), color=colors)
axes[0].set_ylabel("R2 Score")
axes[0].set_title("Individual vs Voting Regressor")

axes[1].scatter(y_test, y_pred, alpha=0.3, s=10)
axes[1].plot([0, 5], [0, 5], "r--", lw=2)
axes[1].set_xlabel("Actual")
axes[1].set_ylabel("Predicted")
axes[1].set_title(f"Voting Regressor (R2={r2_vote:.3f})")

plt.tight_layout()
plt.savefig("07_Ensemble_Stacking_Voting/voting_regressor_plot.png", dpi=150)
plt.close()
