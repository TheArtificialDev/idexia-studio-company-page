"""
Support Vector Machine (SVM) Classifier
========================================
Finds the hyperplane that maximizes the margin between classes.
Uses linear kernel for linearly separable data.

Use when:  Clear margin of separation; medium-sized datasets.
Pros:      Effective in high dimensions; memory efficient (uses support vectors).
Cons:      Slow on large datasets; no probability estimates by default.
"""

import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.datasets import load_breast_cancer
from sklearn.model_selection import train_test_split
from sklearn.svm import SVC
from sklearn.preprocessing import StandardScaler
from sklearn.metrics import (accuracy_score, classification_report,
                             confusion_matrix, roc_curve, auc)

data = load_breast_cancer()
X, y = data.data, data.target

print("=" * 60)
print("SVM CLASSIFIER (LINEAR KERNEL)")
print("=" * 60)

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
scaler = StandardScaler()
X_train_s = scaler.fit_transform(X_train)
X_test_s = scaler.transform(X_test)

model = SVC(kernel="linear", probability=True, random_state=42)
model.fit(X_train_s, y_train)
y_pred = model.predict(X_test_s)
y_prob = model.predict_proba(X_test_s)[:, 1]

print(f"\n{classification_report(y_test, y_pred, target_names=data.target_names)}")
print(f"Number of support vectors: {model.n_support_}")

fig, axes = plt.subplots(1, 2, figsize=(14, 5))

cm = confusion_matrix(y_test, y_pred)
sns.heatmap(cm, annot=True, fmt="d", cmap="Purples", ax=axes[0],
            xticklabels=data.target_names, yticklabels=data.target_names)
axes[0].set_title("Confusion Matrix")

fpr, tpr, _ = roc_curve(y_test, y_prob)
axes[1].plot(fpr, tpr, lw=2, label=f"AUC = {auc(fpr, tpr):.3f}")
axes[1].plot([0, 1], [0, 1], "r--")
axes[1].set_xlabel("FPR")
axes[1].set_ylabel("TPR")
axes[1].set_title("ROC Curve")
axes[1].legend()

plt.tight_layout()
plt.savefig("03_Classification_Linear/svm_classifier_plot.png", dpi=150)
plt.close()

print(f"\n--- Key Takeaways ---")
print(f"- SVM uses only {sum(model.n_support_)} support vectors out of {len(y_train)} samples.")
print(f"- Accuracy: {accuracy_score(y_test, y_pred)*100:.1f}%")
