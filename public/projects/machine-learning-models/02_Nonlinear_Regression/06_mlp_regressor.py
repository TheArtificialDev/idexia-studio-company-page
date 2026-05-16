"""
MLP (Neural Network) Regressor
===============================
Multi-layer perceptron with backpropagation. Uses hidden layers of
neurons with nonlinear activation functions to learn complex mappings.

Use when:  Complex nonlinear relationships; sufficient data.
Pros:      Universal approximator; handles complex patterns.
Cons:      Requires tuning; needs scaling; can overfit; slower training.
"""

import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from sklearn.datasets import fetch_california_housing
from sklearn.model_selection import train_test_split
from sklearn.neural_network import MLPRegressor
from sklearn.preprocessing import StandardScaler
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score

data = fetch_california_housing()
X, y = data.data, data.target

print("=" * 60)
print("MLP (NEURAL NETWORK) REGRESSOR")
print("=" * 60)

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
scaler = StandardScaler()
X_train_s = scaler.fit_transform(X_train)
X_test_s = scaler.transform(X_test)

architectures = {
    "(50,)": (50,),
    "(100,50)": (100, 50),
    "(100,50,25)": (100, 50, 25),
}

results = {}
for name, hidden in architectures.items():
    model = MLPRegressor(hidden_layer_sizes=hidden, max_iter=500, random_state=42,
                         early_stopping=True, validation_fraction=0.1)
    model.fit(X_train_s, y_train)
    y_pred = model.predict(X_test_s)
    r2 = r2_score(y_test, y_pred)
    rmse = np.sqrt(mean_squared_error(y_test, y_pred))
    results[name] = {"r2": r2, "rmse": rmse, "model": model, "pred": y_pred}
    print(f"\nArchitecture {name}: R2={r2:.4f}, RMSE={rmse:.4f}, Epochs={model.n_iter_}")

fig, axes = plt.subplots(1, 2, figsize=(14, 5))

# Architecture comparison
names = list(results.keys())
r2_vals = [results[n]["r2"] for n in names]
axes[0].bar(names, r2_vals, color=["#2196F3", "#4CAF50", "#FF9800"])
axes[0].set_xlabel("Architecture")
axes[0].set_ylabel("R2 Score")
axes[0].set_title("MLP: R2 by Architecture")

# Learning curve of best model
best = max(results, key=lambda k: results[k]["r2"])
loss_curve = results[best]["model"].loss_curve_
axes[1].plot(loss_curve)
axes[1].set_xlabel("Epoch")
axes[1].set_ylabel("Loss")
axes[1].set_title(f"Learning Curve — {best}")

plt.tight_layout()
plt.savefig("02_Nonlinear_Regression/mlp_regressor_plot.png", dpi=150)
plt.close()

print(f"\n--- Key Takeaways ---")
print(f"- Best architecture: {best} with R2={results[best]['r2']:.4f}")
print(f"- Neural networks require careful tuning of architecture and hyperparams.")
print(f"- Always scale features before feeding to MLP.")
