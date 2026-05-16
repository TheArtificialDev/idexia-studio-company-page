"""
Ridge Regression (L2 Regularization)
=====================================
Adds an L2 penalty (sum of squared coefficients) to the loss function.
This shrinks coefficients toward zero but never eliminates them.

Algorithm: OLS + L2 penalty: Loss = ||y - Xw||^2 + alpha * ||w||^2
Use when:  Multicollinearity is present; you want all features retained.
Pros:      Handles multicollinearity well; stable coefficients.
Cons:      Doesn't perform feature selection (all coefficients remain non-zero).
"""

import numpy as np
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from sklearn.datasets import fetch_california_housing
from sklearn.model_selection import train_test_split, cross_val_score
from sklearn.linear_model import Ridge, RidgeCV
from sklearn.preprocessing import StandardScaler
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score

# ── 1. Load Dataset ─────────────────────────────────────────────
data = fetch_california_housing()
X, y = data.data, data.target
feature_names = data.feature_names

print("=" * 60)
print("RIDGE REGRESSION (L2 REGULARIZATION)")
print("=" * 60)

# ── 2. Prepare Data ─────────────────────────────────────────────
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)
scaler = StandardScaler()
X_train_s = scaler.fit_transform(X_train)
X_test_s = scaler.transform(X_test)

# ── 3. Find optimal alpha via cross-validation ──────────────────
alphas = np.logspace(-3, 3, 100)
ridge_cv = RidgeCV(alphas=alphas, scoring="r2", cv=5)
ridge_cv.fit(X_train_s, y_train)
best_alpha = ridge_cv.alpha_
print(f"\nBest alpha (CV): {best_alpha:.4f}")

# ── 4. Train final model ────────────────────────────────────────
model = Ridge(alpha=best_alpha)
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

# ── 6. Coefficient path plot ────────────────────────────────────
fig, axes = plt.subplots(1, 2, figsize=(14, 5))

# Coefficient path across alphas
coefs = []
for a in alphas:
    ridge_temp = Ridge(alpha=a)
    ridge_temp.fit(X_train_s, y_train)
    coefs.append(ridge_temp.coef_)
coefs = np.array(coefs)

for i in range(coefs.shape[1]):
    axes[0].plot(alphas, coefs[:, i], label=feature_names[i])
axes[0].set_xscale("log")
axes[0].set_xlabel("Alpha (log scale)")
axes[0].set_ylabel("Coefficient Value")
axes[0].set_title("Ridge Coefficient Path")
axes[0].axvline(best_alpha, color="black", linestyle="--", label=f"Best alpha={best_alpha:.2f}")
axes[0].legend(fontsize=7, loc="best")

# Actual vs Predicted
axes[1].scatter(y_test, y_pred, alpha=0.3, s=10)
axes[1].plot([y_test.min(), y_test.max()], [y_test.min(), y_test.max()], "r--", lw=2)
axes[1].set_xlabel("Actual")
axes[1].set_ylabel("Predicted")
axes[1].set_title(f"Actual vs Predicted (R2={r2:.3f})")

plt.tight_layout()
plt.savefig("01_Linear_Regression/ridge_regression_plot.png", dpi=150)
plt.close()

print(f"\n--- Key Takeaways ---")
print(f"- Ridge keeps all {len(feature_names)} features but shrinks coefficients.")
print(f"- Optimal alpha={best_alpha:.4f} found via 5-fold cross-validation.")
print(f"- R2={r2:.4f} — comparable to OLS but more stable with multicollinearity.")
