"""
K-Nearest Neighbors Regressor
==============================
Predicts the target as the average (or weighted average) of the k
nearest training samples in feature space.

Use when:  Non-parametric model needed; moderate-sized datasets.
Pros:      Simple; no training phase; captures local patterns.
Cons:      Slow at prediction time; sensitive to scaling and k.
"""

import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from sklearn.datasets import load_diabetes
from sklearn.model_selection import train_test_split
from sklearn.neighbors import KNeighborsRegressor
from sklearn.preprocessing import StandardScaler
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score

data = load_diabetes()
X, y = data.data, data.target

print("=" * 60)
print("K-NEAREST NEIGHBORS REGRESSOR")
print("=" * 60)

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
scaler = StandardScaler()
X_train_s = scaler.fit_transform(X_train)
X_test_s = scaler.transform(X_test)

k_values = list(range(1, 31))
train_scores, test_scores = [], []

for k in k_values:
    model = KNeighborsRegressor(n_neighbors=k)
    model.fit(X_train_s, y_train)
    train_scores.append(r2_score(y_train, model.predict(X_train_s)))
    test_scores.append(r2_score(y_test, model.predict(X_test_s)))

best_k = k_values[np.argmax(test_scores)]
best_model = KNeighborsRegressor(n_neighbors=best_k).fit(X_train_s, y_train)
y_pred = best_model.predict(X_test_s)

mae = mean_absolute_error(y_test, y_pred)
rmse = np.sqrt(mean_squared_error(y_test, y_pred))
r2 = r2_score(y_test, y_pred)

print(f"\nBest k: {best_k}")
print(f"MAE:  {mae:.4f}")
print(f"RMSE: {rmse:.4f}")
print(f"R2:   {r2:.4f}")

fig, axes = plt.subplots(1, 2, figsize=(14, 5))

axes[0].plot(k_values, train_scores, "b-o", markersize=3, label="Train R2")
axes[0].plot(k_values, test_scores, "r-o", markersize=3, label="Test R2")
axes[0].axvline(best_k, color="green", linestyle="--", label=f"Best k={best_k}")
axes[0].set_xlabel("k (Number of Neighbors)")
axes[0].set_ylabel("R2 Score")
axes[0].set_title("KNN: R2 vs k")
axes[0].legend()

axes[1].scatter(y_test, y_pred, alpha=0.5, s=20)
axes[1].plot([y_test.min(), y_test.max()], [y_test.min(), y_test.max()], "r--", lw=2)
axes[1].set_xlabel("Actual")
axes[1].set_ylabel("Predicted")
axes[1].set_title(f"KNN Regressor (k={best_k}, R2={r2:.3f})")

plt.tight_layout()
plt.savefig("02_Nonlinear_Regression/knn_regressor_plot.png", dpi=150)
plt.close()

print(f"\n--- Key Takeaways ---")
print(f"- KNN is non-parametric: no model training, just memorization.")
print(f"- Small k = flexible (low bias, high variance); large k = smooth (high bias).")
print(f"- Requires feature scaling for distance-based computation.")
