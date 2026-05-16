"""
Stacking Classifier
===================
Trains a meta-model (final estimator) that learns how to best combine
predictions from multiple base classifiers.

Use when:  You want to learn the optimal combination of diverse models.
Pros:      Often outperforms voting; learns optimal weights.
Cons:      More complex; risk of overfitting; slower training.
"""

import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.datasets import load_breast_cancer
from sklearn.model_selection import train_test_split
from sklearn.ensemble import (StackingClassifier, RandomForestClassifier,
                              GradientBoostingClassifier)
from sklearn.linear_model import LogisticRegression
from sklearn.svm import SVC
from sklearn.preprocessing import StandardScaler
from sklearn.pipeline import make_pipeline
from sklearn.metrics import accuracy_score, confusion_matrix

data = load_breast_cancer()
X, y = data.data, data.target

print("=" * 60)
print("STACKING CLASSIFIER")
print("=" * 60)

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

base_estimators = [
    ("rf", RandomForestClassifier(n_estimators=100, random_state=42)),
    ("svc", make_pipeline(StandardScaler(), SVC(random_state=42))),
    ("gb", GradientBoostingClassifier(n_estimators=100, random_state=42)),
]

stacking = StackingClassifier(
    estimators=base_estimators,
    final_estimator=LogisticRegression(max_iter=10000),
    cv=5
)
stacking.fit(X_train, y_train)
y_pred = stacking.predict(X_test)
stack_acc = accuracy_score(y_test, y_pred)

# Compare with individual models
results = {}
for name, est in base_estimators:
    est.fit(X_train, y_train)
    results[name] = accuracy_score(y_test, est.predict(X_test))
results["Stacking"] = stack_acc

print(f"\nResults:")
for name, acc in results.items():
    print(f"  {name:<10}: {acc*100:.1f}%")

fig, axes = plt.subplots(1, 2, figsize=(14, 5))

colors = ["#90CAF9"]*len(base_estimators) + ["#E91E63"]
axes[0].bar(list(results.keys()), [v*100 for v in results.values()], color=colors)
axes[0].set_ylabel("Accuracy (%)")
axes[0].set_title("Base Models vs Stacking")

cm = confusion_matrix(y_test, y_pred)
sns.heatmap(cm, annot=True, fmt="d", cmap="RdPu", ax=axes[1],
            xticklabels=data.target_names, yticklabels=data.target_names)
axes[1].set_title("Stacking Confusion Matrix")

plt.tight_layout()
plt.savefig("07_Ensemble_Stacking_Voting/stacking_classifier_plot.png", dpi=150)
plt.close()

print(f"\n--- Key Takeaways ---")
print(f"- Stacking uses a meta-learner to combine base model predictions.")
print(f"- Meta-learner: LogisticRegression (learns optimal combination).")
