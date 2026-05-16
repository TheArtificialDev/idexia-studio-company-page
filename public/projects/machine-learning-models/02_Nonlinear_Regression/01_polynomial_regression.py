"""
Polynomial Regression
=====================
Extends linear regression by adding polynomial features (x^2, x^3, x1*x2, etc.)
to capture nonlinear relationships while still using linear model fitting.

Use when:  The relationship between features and target is curved/nonlinear.
Pros:      Simple extension of linear regression; captures curvature.
Cons:      Prone to overfitting with high degrees; feature explosion.
"""

import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from sklearn.datasets import load_diabetes
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.preprocessing import PolynomialFeatures, StandardScaler
from sklearn.pipeline import Pipeline
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score

data = load_diabetes()
X, y = data.data, data.target

print("=" * 60)
print("POLYNOMIAL REGRESSION")
print("=" * 60)

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

results = {}
for degree in [1, 2, 3]:
    pipe = Pipeline([
        ("scaler", StandardScaler()),
        ("poly", PolynomialFeatures(degree=degree, include_bias=False)),
        ("lr", LinearRegression())
    ])
    pipe.fit(X_train, y_train)
    y_pred = pipe.predict(X_test)
    r2 = r2_score(y_test, y_pred)
    rmse = np.sqrt(mean_squared_error(y_test, y_pred))
    n_features = pipe.named_steps["poly"].n_output_features_
    results[degree] = {"r2": r2, "rmse": rmse, "n_features": n_features, "pred": y_pred}
    print(f"\nDegree {degree}: R2={r2:.4f}, RMSE={rmse:.4f}, Features={n_features}")

fig, axes = plt.subplots(1, 2, figsize=(14, 5))

degrees = list(results.keys())
r2_vals = [results[d]["r2"] for d in degrees]
axes[0].bar([f"Degree {d}" for d in degrees], r2_vals, color=["#2196F3", "#4CAF50", "#FF9800"])
axes[0].set_ylabel("R2 Score")
axes[0].set_title("R2 vs Polynomial Degree")

best_degree = max(results, key=lambda d: results[d]["r2"])
y_pred_best = results[best_degree]["pred"]
axes[1].scatter(y_test, y_pred_best, alpha=0.5, s=20)
axes[1].plot([y_test.min(), y_test.max()], [y_test.min(), y_test.max()], "r--", lw=2)
axes[1].set_xlabel("Actual")
axes[1].set_ylabel("Predicted")
axes[1].set_title(f"Best: Degree {best_degree} (R2={results[best_degree]['r2']:.4f})")

plt.tight_layout()
plt.savefig("02_Nonlinear_Regression/polynomial_regression_plot.png", dpi=150)
plt.close()

print(f"\n--- Key Takeaways ---")
print(f"- Degree 2 often strikes the best bias-variance tradeoff.")
print(f"- Higher degrees risk overfitting (note degree 3 with {results[3]['n_features']} features).")
