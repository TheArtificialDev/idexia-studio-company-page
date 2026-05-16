"""
Lasso Regression (L1 Regularization)
=====================================
Adds an L1 penalty (sum of absolute coefficients) to the loss function.
Unlike Ridge, Lasso can drive coefficients exactly to zero — performing
automatic feature selection.

Algorithm: OLS + L1 penalty: Loss = ||y - Xw||^2 + alpha * ||w||_1
Use when:  You suspect many features are irrelevant; want feature selection.
Pros:      Automatic feature selection; sparse models.
Cons:      Can be unstable with highly correlated features.
"""

import numpy as np
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from sklearn.datasets import fetch_california_housing
from sklearn.model_selection import train_test_split
from sklearn.linear_model import Lasso, LassoCV
from sklearn.preprocessing import StandardScaler
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score

# ── 1. Load Dataset ─────────────────────────────────────────────
data = fetch_california_housing()
X, y = data.data, data.target
feature_names = data.feature_names

print("=" * 60)
print("LASSO REGRESSION (L1 REGULARIZATION)")
print("=" * 60)

# ── 2. Prepare Data ─────────────────────────────────────────────
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)
scaler = StandardScaler()
X_train_s = scaler.fit_transform(X_train)
X_test_s = scaler.transform(X_test)

# ── 3. Find optimal alpha ───────────────────────────────────────
lasso_cv = LassoCV(cv=5, random_state=42, max_iter=10000)
lasso_cv.fit(X_train_s, y_train)
best_alpha = lasso_cv.alpha_
print(f"\nBest alpha (CV): {best_alpha:.6f}")

# ── 4. Train final model ────────────────────────────────────────
model = Lasso(alpha=best_alpha, max_iter=10000)
model.fit(X_train_s, y_train)

# ── 5. Evaluate ─────────────────────────────────────────────────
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

# ── 6. Feature Selection Analysis ───────────────────────────────
print(f"\n--- Feature Coefficients ---")
n_zero = 0
for name, coef in zip(feature_names, model.coef_):
    status = " (DROPPED)" if coef == 0 else ""
    print(f"  {name:>12s}: {coef:>10.4f}{status}")
    if coef == 0:
        n_zero += 1

print(f"\nFeatures retained: {len(feature_names) - n_zero}/{len(feature_names)}")
print(f"Features dropped:  {n_zero}/{len(feature_names)}")

# ── 7. Visualization ────────────────────────────────────────────
fig, axes = plt.subplots(1, 2, figsize=(14, 5))

# Coefficient path
alphas_path = np.logspace(-5, 1, 100)
coefs = []
for a in alphas_path:
    lasso_temp = Lasso(alpha=a, max_iter=10000)
    lasso_temp.fit(X_train_s, y_train)
    coefs.append(lasso_temp.coef_)
coefs = np.array(coefs)

for i in range(coefs.shape[1]):
    axes[0].plot(alphas_path, coefs[:, i], label=feature_names[i])
axes[0].set_xscale("log")
axes[0].set_xlabel("Alpha (log scale)")
axes[0].set_ylabel("Coefficient Value")
axes[0].set_title("Lasso Coefficient Path (Feature Selection)")
axes[0].axvline(best_alpha, color="black", linestyle="--", alpha=0.7)
axes[0].legend(fontsize=7)

# Non-zero coefficients bar chart
mask = model.coef_ != 0
axes[1].barh(
    [feature_names[i] for i in range(len(feature_names)) if mask[i]],
    model.coef_[mask]
)
axes[1].set_xlabel("Coefficient Value")
axes[1].set_title(f"Retained Features (alpha={best_alpha:.4f})")

plt.tight_layout()
plt.savefig("01_Linear_Regression/lasso_regression_plot.png", dpi=150)
plt.close()

print(f"\n--- Key Takeaways ---")
print(f"- Lasso automatically selected {len(feature_names) - n_zero} features out of {len(feature_names)}.")
print(f"- R2={r2:.4f} with a sparser, more interpretable model.")
print(f"- Useful when you suspect many features are noise.")
