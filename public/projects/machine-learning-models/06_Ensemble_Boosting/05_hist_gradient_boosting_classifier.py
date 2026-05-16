"""
HistGradientBoosting Classifier
================================
Histogram-based gradient boosting — scikit-learn's answer to LightGBM.
Bins features into histograms for much faster training on large datasets.

Use when:  Large datasets; native missing value support needed.
Pros:      Very fast; handles missing values; competitive accuracy.
Cons:      Less interpretable; less community than XGBoost.
"""

import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.datasets import load_breast_cancer
from sklearn.model_selection import train_test_split
from sklearn.ensemble import HistGradientBoostingClassifier, GradientBoostingClassifier
from sklearn.metrics import accuracy_score, confusion_matrix
import time

data = load_breast_cancer()
X, y = data.data, data.target

print("=" * 60)
print("HIST GRADIENT BOOSTING CLASSIFIER")
print("=" * 60)

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

t0 = time.time()
gb = GradientBoostingClassifier(n_estimators=200, random_state=42).fit(X_train, y_train)
gb_time = time.time() - t0

t0 = time.time()
hgb = HistGradientBoostingClassifier(max_iter=200, random_state=42).fit(X_train, y_train)
hgb_time = time.time() - t0

gb_acc = accuracy_score(y_test, gb.predict(X_test))
hgb_acc = accuracy_score(y_test, hgb.predict(X_test))

print(f"\nGradientBoosting:      Acc={gb_acc*100:.1f}%, Time={gb_time:.3f}s")
print(f"HistGradientBoosting:  Acc={hgb_acc*100:.1f}%, Time={hgb_time:.3f}s")
print(f"Speedup: {gb_time/hgb_time:.1f}x faster")

fig, axes = plt.subplots(1, 2, figsize=(14, 5))

axes[0].bar(["GB", "HistGB"], [gb_acc*100, hgb_acc*100], color=["#2196F3", "#4CAF50"])
axes[0].set_ylabel("Accuracy (%)")
axes[0].set_title("Accuracy Comparison")

axes[1].bar(["GB", "HistGB"], [gb_time*1000, hgb_time*1000], color=["#2196F3", "#4CAF50"])
axes[1].set_ylabel("Time (ms)")
axes[1].set_title("Training Time Comparison")

plt.tight_layout()
plt.savefig("06_Ensemble_Boosting/hist_gb_classifier_plot.png", dpi=150)
plt.close()

print(f"\n--- Key Takeaways ---")
print(f"- HistGB is the fast, modern alternative in sklearn.")
print(f"- Natively handles missing values (no imputation needed).")
