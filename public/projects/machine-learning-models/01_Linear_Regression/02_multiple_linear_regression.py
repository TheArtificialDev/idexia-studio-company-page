"""
Multiple Linear Regression
===========================
Extends simple linear regression to use ALL features simultaneously.
Fits the equation: y = b0 + b1*x1 + b2*x2 + ... + bn*xn

Algorithm: Ordinary Least Squares (OLS)
Use when:  Multiple features may contribute to the prediction.
Pros:      Fast, interpretable coefficients, good baseline.
Cons:      Assumes linearity; sensitive to multicollinearity.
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
from sklearn.preprocessing import StandardScaler
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score

# ── 1. Load Dataset ─────────────────────────────────────────────
data = fetch_california_housing()
df = pd.DataFrame(data.data, columns=data.feature_names)
df["MedHouseVal"] = data.target

print("=" * 60)
print("MULTIPLE LINEAR REGRESSION")
print("=" * 60)
print(f"\nDataset shape: {df.shape}")
print(f"Features used: {list(data.feature_names)}")

# ── 2. Prepare Data ─────────────────────────────────────────────
X = df[data.feature_names].values
y = df["MedHouseVal"].values

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

scaler = StandardScaler()
X_train_scaled = scaler.fit_transform(X_train)
X_test_scaled = scaler.transform(X_test)

# ── 3. Train Model ──────────────────────────────────────────────
model = LinearRegression()
model.fit(X_train_scaled, y_train)

print(f"\nIntercept: {model.intercept_:.4f}")
print(f"\nCoefficients (standardized):")
for name, coef in sorted(zip(data.feature_names, model.coef_), key=lambda x: abs(x[1]), reverse=True):
    print(f"  {name:>12s}: {coef:>10.4f}")

# ── 4. Predict & Evaluate ───────────────────────────────────────
y_pred = model.predict(X_test_scaled)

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
fig, axes = plt.subplots(1, 3, figsize=(18, 5))

# Actual vs Predicted
axes[0].scatter(y_test, y_pred, alpha=0.3, s=10)
axes[0].plot([y_test.min(), y_test.max()], [y_test.min(), y_test.max()], "r--", lw=2)
axes[0].set_xlabel("Actual")
axes[0].set_ylabel("Predicted")
axes[0].set_title("Actual vs Predicted")

# Feature importance (absolute coefficients)
importance = np.abs(model.coef_)
sorted_idx = importance.argsort()
axes[1].barh([data.feature_names[i] for i in sorted_idx], importance[sorted_idx])
axes[1].set_xlabel("Absolute Coefficient")
axes[1].set_title("Feature Importance (Standardized)")

# Residuals distribution
residuals = y_test - y_pred
axes[2].hist(residuals, bins=50, edgecolor="black", alpha=0.7)
axes[2].axvline(x=0, color="red", linestyle="--")
axes[2].set_xlabel("Residual")
axes[2].set_ylabel("Frequency")
axes[2].set_title("Residual Distribution")

plt.tight_layout()
plt.savefig("01_Linear_Regression/multiple_linear_regression_plot.png", dpi=150)
plt.close()

# ── 6. Key Takeaways ────────────────────────────────────────────
print(f"\n--- Key Takeaways ---")
print(f"- Using all {len(data.feature_names)} features, R2 improved to {r2:.4f}")
print(f"- Most influential feature: {data.feature_names[np.argmax(np.abs(model.coef_))]}")
print(f"- Average prediction error: ${mae * 100000:.0f}")
