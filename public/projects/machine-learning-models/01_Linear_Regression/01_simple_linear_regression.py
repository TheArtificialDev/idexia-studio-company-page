"""
Simple Linear Regression
========================
The most basic form of regression — fits a straight line (y = mx + b)
using a single feature to predict the target variable.

Algorithm: Ordinary Least Squares (OLS)
Use when:  You suspect a linear relationship between one feature and the target.
Pros:      Fast, interpretable, no hyperparameters.
Cons:      Only captures linear relationships; limited to one feature.
"""

import numpy as np
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.datasets import fetch_california_housing
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score

# ── 1. Load Dataset ─────────────────────────────────────────────
data = fetch_california_housing()
df = pd.DataFrame(data.data, columns=data.feature_names)
df["MedHouseVal"] = data.target

print("=" * 60)
print("SIMPLE LINEAR REGRESSION")
print("=" * 60)
print(f"\nDataset shape: {df.shape}")
print(f"Feature used:  MedInc (Median Income)")
print(f"Target:        MedHouseVal (Median House Value)")

# ── 2. Prepare Data ─────────────────────────────────────────────
X = df[["MedInc"]].values
y = df["MedHouseVal"].values

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

# ── 3. Train Model ──────────────────────────────────────────────
model = LinearRegression()
model.fit(X_train, y_train)

print(f"\nCoefficient (slope):  {model.coef_[0]:.4f}")
print(f"Intercept:            {model.intercept_:.4f}")

# ── 4. Predict & Evaluate ───────────────────────────────────────
y_pred = model.predict(X_test)

mae = mean_absolute_error(y_test, y_pred)
mse = mean_squared_error(y_test, y_pred)
rmse = np.sqrt(mse)
r2 = r2_score(y_test, y_pred)

print(f"\n--- Evaluation Metrics ---")
print(f"MAE:  {mae:.4f}")
print(f"MSE:  {mse:.4f}")
print(f"RMSE: {rmse:.4f}")
print(f"R2:   {r2:.4f}")

# ── 5. Visualization ────────────────────────────────────────────
fig, axes = plt.subplots(1, 2, figsize=(14, 5))

# Scatter + regression line
axes[0].scatter(X_test, y_test, alpha=0.3, s=10, label="Actual")
sort_idx = X_test.flatten().argsort()
axes[0].plot(X_test[sort_idx], y_pred[sort_idx], color="red", linewidth=2, label="Predicted")
axes[0].set_xlabel("Median Income")
axes[0].set_ylabel("Median House Value")
axes[0].set_title("Simple Linear Regression — Fit")
axes[0].legend()

# Residuals
residuals = y_test - y_pred
axes[1].scatter(y_pred, residuals, alpha=0.3, s=10)
axes[1].axhline(y=0, color="red", linestyle="--")
axes[1].set_xlabel("Predicted Values")
axes[1].set_ylabel("Residuals")
axes[1].set_title("Residual Plot")

plt.tight_layout()
plt.savefig("01_Linear_Regression/simple_linear_regression_plot.png", dpi=150)
plt.close()

# ── 6. Key Takeaways ────────────────────────────────────────────
print(f"\n--- Key Takeaways ---")
print(f"- Using only MedInc, we explain {r2*100:.1f}% of variance in house values.")
print(f"- The coefficient ({model.coef_[0]:.4f}) means for each $10k increase in")
print(f"  median income, house value increases by ~${model.coef_[0]*100000:.0f}.")
print(f"- Simple but limited — multiple features would improve R2 significantly.")
