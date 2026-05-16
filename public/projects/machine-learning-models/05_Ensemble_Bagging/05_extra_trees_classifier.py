"""
Extra Trees Classifier (Extremely Randomized Trees)
====================================================
Similar to Random Forest but splits are chosen completely at random
instead of searching for the best split. Even more randomization.

Use when:  Want faster training than RF; high-dimensional data.
Pros:      Faster than RF; lower variance; less overfitting.
Cons:      Slightly higher bias than RF due to random splits.
"""

import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.datasets import load_breast_cancer
from sklearn.model_selection import train_test_split
from sklearn.ensemble import ExtraTreesClassifier, RandomForestClassifier
from sklearn.metrics import accuracy_score, confusion_matrix
import time

data = load_breast_cancer()
X, y = data.data, data.target

print("=" * 60)
print("EXTRA TREES CLASSIFIER")
print("=" * 60)

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

t0 = time.time()
rf = RandomForestClassifier(n_estimators=200, random_state=42).fit(X_train, y_train)
rf_time = time.time() - t0

t0 = time.time()
et = ExtraTreesClassifier(n_estimators=200, random_state=42).fit(X_train, y_train)
et_time = time.time() - t0

rf_acc = accuracy_score(y_test, rf.predict(X_test))
et_acc = accuracy_score(y_test, et.predict(X_test))

print(f"\nRandom Forest:  Acc={rf_acc*100:.1f}%, Time={rf_time:.3f}s")
print(f"Extra Trees:    Acc={et_acc*100:.1f}%, Time={et_time:.3f}s")

fig, axes = plt.subplots(1, 2, figsize=(14, 5))

x = np.arange(2)
axes[0].bar(x - 0.15, [rf_acc*100, rf_time*1000], 0.3, label="Random Forest")
axes[0].bar(x + 0.15, [et_acc*100, et_time*1000], 0.3, label="Extra Trees")
axes[0].set_xticks(x)
axes[0].set_xticklabels(["Accuracy (%)", "Time (ms)"])
axes[0].set_title("Random Forest vs Extra Trees")
axes[0].legend()

importance = et.feature_importances_
top_idx = importance.argsort()[-10:]
axes[1].barh([data.feature_names[i] for i in top_idx], importance[top_idx], color="#9C27B0")
axes[1].set_title("Extra Trees — Top Feature Importances")

plt.tight_layout()
plt.savefig("05_Ensemble_Bagging/extra_trees_classifier_plot.png", dpi=150)
plt.close()

print(f"\n--- Key Takeaways ---")
print(f"- Extra Trees is typically faster than RF due to random splits.")
print(f"- Accuracy is competitive; sometimes even better due to reduced variance.")
