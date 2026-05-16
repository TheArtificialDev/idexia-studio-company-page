"""
AdaBoost Classifier
===================
Adaptive Boosting — sequentially trains weak classifiers (usually stumps),
re-weighting misclassified samples so the next learner focuses on them.

Use when:  Simple base learners; boosting weak classifiers.
Pros:      Simple; less prone to overfitting than deep trees.
Cons:      Sensitive to noisy data and outliers.
"""

import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.datasets import load_breast_cancer
from sklearn.model_selection import train_test_split
from sklearn.ensemble import AdaBoostClassifier
from sklearn.metrics import accuracy_score, confusion_matrix

data = load_breast_cancer()
X, y = data.data, data.target

print("=" * 60)
print("ADABOOST CLASSIFIER")
print("=" * 60)

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

n_list = [10, 50, 100, 200, 500]
results = {}
for n in n_list:
    model = AdaBoostClassifier(n_estimators=n, random_state=42, algorithm="SAMME")
    model.fit(X_train, y_train)
    acc = accuracy_score(y_test, model.predict(X_test))
    results[n] = acc
    print(f"  n_estimators={n:<4}: Accuracy={acc*100:.1f}%")

best_n = max(results, key=results.get)
model = AdaBoostClassifier(n_estimators=best_n, random_state=42, algorithm="SAMME")
model.fit(X_train, y_train)
y_pred = model.predict(X_test)

fig, axes = plt.subplots(1, 2, figsize=(14, 5))
axes[0].plot(n_list, [results[n]*100 for n in n_list], "g-o")
axes[0].set_xlabel("Number of Estimators")
axes[0].set_ylabel("Accuracy (%)")
axes[0].set_title("AdaBoost: Accuracy vs Estimators")

cm = confusion_matrix(y_test, y_pred)
sns.heatmap(cm, annot=True, fmt="d", cmap="YlGn", ax=axes[1],
            xticklabels=data.target_names, yticklabels=data.target_names)
axes[1].set_title(f"Confusion Matrix (n={best_n})")

plt.tight_layout()
plt.savefig("06_Ensemble_Boosting/adaboost_classifier_plot.png", dpi=150)
plt.close()

print(f"\n--- Key Takeaways ---")
print(f"- AdaBoost: {results[best_n]*100:.1f}% accuracy with {best_n} estimators.")
print(f"- Combines many weak learners into a strong ensemble.")
