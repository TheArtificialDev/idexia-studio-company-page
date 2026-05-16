"""
Elastic Net Regression
======================
Combines both L1 (Lasso) and L2 (Ridge) penalties. The l1_ratio parameter
controls the mix: 0 = pure Ridge, 1 = pure Lasso.

Algorithm: OLS + L1 + L2 penalty
Use when:  You want feature selection (L1) with stability (L2).
Pros:      Best of both worlds; handles correlated features.
Cons:      Two hyperparameters to tune (alpha and l1_ratio).
"""

import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from sklearn.datasets import fetch_california_housing
from sklearn.model_selection import train_test_split
from sklearn.linear_model import ElasticNet, ElasticNetCV
from sklearn.preprocessing import StandardScaler
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score

data = fetch_california_housing()
X, y = data.data, data.target
feature_names = data.feature_names

print("=" * 60)
print("ELASTIC NET REGRESSION")
print("=" * 60)

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
scaler = StandardScaler()
X_train_s = scaler.fit_transform(X_train)
X_test_s = scaler.transform(X_test)

l1_ratios = [0.1, 0.3, 0.5, 0.7, 0.9, 0.95, 0.99]
enet_cv = ElasticNetCV(l1_ratio=l1_ratios, cv=5, random_state=42, max_iter=10000)
enet_cv.fit(X_train_s, y_train)

print(f"\nBest alpha:    {enet_cv.alpha_:.6f}")
print(f"Best l1_ratio: {enet_cv.l1_ratio_:.2f}")

model = ElasticNet(alpha=enet_cv.alpha_, l1_ratio=enet_cv.l1_ratio_, max_iter=10000)
model.fit(X_train_s, y_train)

y_pred = model.predict(X_test_s)
mae = mean_absolute_error(y_test, y_pred)
mse = mean_squared_error(y_test, y_pred)
rmse = np.sqrt(mse)
r2 = r2_score(y_test, y_pred)

print(f"\n--- Evaluation Metrics ---")
print(f"MAE:  {mae:.4f}")
print(f"MSE:  {mse:.4f}")
print(f"RMSE: {rmse:.4f}")
print(f"R2:   {r2:.4f}")

n_zero = sum(1 for c in model.coef_ if c == 0)
print(f"\nFeatures retained: {len(feature_names)-n_zero}/{len(feature_names)}")

fig, axes = plt.subplots(1, 2, figsize=(14, 5))

r2_scores = {}
for lr in l1_ratios:
    en = ElasticNet(alpha=enet_cv.alpha_, l1_ratio=lr, max_iter=10000)
    en.fit(X_train_s, y_train)
    r2_scores[lr] = r2_score(y_test, en.predict(X_test_s))

axes[0].bar([str(k) for k in r2_scores.keys()], r2_scores.values(), color="steelblue")
axes[0].set_xlabel("L1 Ratio")
axes[0].set_ylabel("R2 Score")
axes[0].set_title("R2 Score vs L1 Ratio")

colors = ["green" if c > 0 else "red" for c in model.coef_]
axes[1].barh(list(feature_names), model.coef_, color=colors)
axes[1].set_xlabel("Coefficient Value")
axes[1].set_title("Elastic Net Coefficients")

plt.tight_layout()
plt.savefig("01_Linear_Regression/elastic_net_plot.png", dpi=150)
plt.close()

print(f"\n--- Key Takeaways ---")
print(f"- Elastic Net combines L1+L2 with l1_ratio={enet_cv.l1_ratio_:.2f}")
print(f"- R2={r2:.4f} with controlled sparsity.")
