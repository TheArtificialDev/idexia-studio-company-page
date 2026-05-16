"""
Decision Tree Regressor
=======================
Splits the feature space into rectangular regions using recursive binary
partitioning, predicting the mean value in each leaf region.

Use when:  Non-linear relationships; need interpretability.
Pros:      No scaling needed; handles interactions; visual tree.
Cons:      Prone to overfitting; high variance; unstable.
"""

import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from sklearn.datasets import fetch_california_housing
from sklearn.model_selection import train_test_split, cross_val_score
from sklearn.tree import DecisionTreeRegressor, plot_tree
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score

data = fetch_california_housing()
X, y = data.data, data.target
feature_names = data.feature_names

print("=" * 60)
print("DECISION TREE REGRESSOR")
print("=" * 60)

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

depths = [3, 5, 10, 15, None]
results = {}
for d in depths:
    model = DecisionTreeRegressor(max_depth=d, random_state=42)
    model.fit(X_train, y_train)
    y_pred = model.predict(X_test)
    r2_train = r2_score(y_train, model.predict(X_train))
    r2_test = r2_score(y_test, y_pred)
    results[str(d)] = {"r2_train": r2_train, "r2_test": r2_test, "model": model, "pred": y_pred}
    print(f"\nmax_depth={str(d):>4s}: Train R2={r2_train:.4f}, Test R2={r2_test:.4f}")

fig, axes = plt.subplots(1, 2, figsize=(14, 5))

d_labels = [str(d) for d in depths]
train_r2s = [results[d]["r2_train"] for d in d_labels]
test_r2s = [results[d]["r2_test"] for d in d_labels]
x_pos = np.arange(len(d_labels))
axes[0].bar(x_pos - 0.15, train_r2s, 0.3, label="Train", color="#2196F3")
axes[0].bar(x_pos + 0.15, test_r2s, 0.3, label="Test", color="#FF9800")
axes[0].set_xticks(x_pos)
axes[0].set_xticklabels(d_labels)
axes[0].set_xlabel("Max Depth")
axes[0].set_ylabel("R2 Score")
axes[0].set_title("Train vs Test R2 by Depth (Overfitting Analysis)")
axes[0].legend()

importance = results["5"]["model"].feature_importances_
sorted_idx = importance.argsort()
axes[1].barh([feature_names[i] for i in sorted_idx], importance[sorted_idx], color="#4CAF50")
axes[1].set_xlabel("Feature Importance")
axes[1].set_title("Feature Importance (depth=5)")

plt.tight_layout()
plt.savefig("02_Nonlinear_Regression/decision_tree_regressor_plot.png", dpi=150)
plt.close()

print(f"\n--- Key Takeaways ---")
print(f"- Unrestricted trees (depth=None) overfit: train R2~1.0 but test R2 drops.")
print(f"- Moderate depth (5-10) balances bias and variance.")
print(f"- Top feature: {feature_names[np.argmax(results['5']['model'].feature_importances_)]}")
