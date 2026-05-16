"""
SGD Classifier
==============
Stochastic Gradient Descent for linear classification. Supports
various loss functions (hinge=SVM, log_loss=logistic, etc.).

Use when:  Very large datasets; online / incremental learning.
Pros:      Extremely fast; memory efficient; supports partial_fit.
Cons:      Requires tuning; sensitive to feature scaling.
"""

import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.datasets import load_breast_cancer
from sklearn.model_selection import train_test_split
from sklearn.linear_model import SGDClassifier
from sklearn.preprocessing import StandardScaler
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix

data = load_breast_cancer()
X, y = data.data, data.target

print("=" * 60)
print("SGD CLASSIFIER")
print("=" * 60)

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
scaler = StandardScaler()
X_train_s = scaler.fit_transform(X_train)
X_test_s = scaler.transform(X_test)

losses = {"hinge": "SVM", "log_loss": "Logistic", "perceptron": "Perceptron"}
results = {}
for loss, name in losses.items():
    model = SGDClassifier(loss=loss, max_iter=1000, random_state=42)
    model.fit(X_train_s, y_train)
    y_pred = model.predict(X_test_s)
    acc = accuracy_score(y_test, y_pred)
    results[loss] = {"acc": acc, "pred": y_pred, "name": name}
    print(f"  {name:<12}: Accuracy={acc*100:.1f}%")

fig, axes = plt.subplots(1, 3, figsize=(18, 5))
for ax, (loss, res) in zip(axes, results.items()):
    cm = confusion_matrix(y_test, res["pred"])
    sns.heatmap(cm, annot=True, fmt="d", cmap="Oranges", ax=ax,
                xticklabels=data.target_names, yticklabels=data.target_names)
    ax.set_title(f"{res['name']} (Acc={res['acc']*100:.1f}%)")

plt.tight_layout()
plt.savefig("03_Classification_Linear/sgd_classifier_plot.png", dpi=150)
plt.close()

print(f"\n--- Key Takeaways ---")
print(f"- SGD supports multiple loss functions in one framework.")
print(f"- 'hinge' loss mimics SVM, 'log_loss' mimics Logistic Regression.")
print(f"- Ideal for datasets too large to fit in memory (use partial_fit).")
