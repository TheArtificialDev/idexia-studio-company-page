"""
Support Vector Regression (SVR)
===============================
Uses the kernel trick to map data into higher-dimensional space and
fits a regression within an epsilon-insensitive tube.

Use when:  Non-linear relationships; medium-sized datasets.
Pros:      Powerful nonlinear modeling; robust to outliers.
Cons:      Slow on large datasets; sensitive to feature scaling.
"""

import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from sklearn.datasets import load_diabetes
from sklearn.model_selection import train_test_split
from sklearn.svm import SVR
from sklearn.preprocessing import StandardScaler
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score

data = load_diabetes()
X, y = data.data, data.target

print("=" * 60)
print("SUPPORT VECTOR REGRESSION (SVR)")
print("=" * 60)

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
scaler = StandardScaler()
X_train_s = scaler.fit_transform(X_train)
X_test_s = scaler.transform(X_test)

kernels = {"linear": "Linear", "rbf": "RBF (Gaussian)", "poly": "Polynomial"}
results = {}

for kernel, name in kernels.items():
    model = SVR(kernel=kernel, C=1.0, epsilon=0.1)
    model.fit(X_train_s, y_train)
    y_pred = model.predict(X_test_s)
    r2 = r2_score(y_test, y_pred)
    rmse = np.sqrt(mean_squared_error(y_test, y_pred))
    results[kernel] = {"r2": r2, "rmse": rmse, "pred": y_pred, "name": name}
    print(f"\n{name} kernel: R2={r2:.4f}, RMSE={rmse:.4f}")

fig, axes = plt.subplots(1, 3, figsize=(18, 5))
for ax, (kernel, res) in zip(axes, results.items()):
    ax.scatter(y_test, res["pred"], alpha=0.5, s=20)
    ax.plot([y_test.min(), y_test.max()], [y_test.min(), y_test.max()], "r--", lw=2)
    ax.set_xlabel("Actual")
    ax.set_ylabel("Predicted")
    ax.set_title(f"SVR — {res['name']} (R2={res['r2']:.3f})")

plt.tight_layout()
plt.savefig("02_Nonlinear_Regression/svr_plot.png", dpi=150)
plt.close()

best = max(results, key=lambda k: results[k]["r2"])
print(f"\n--- Key Takeaways ---")
print(f"- Best kernel: {results[best]['name']} with R2={results[best]['r2']:.4f}")
print(f"- SVR is powerful but requires careful scaling and kernel selection.")
