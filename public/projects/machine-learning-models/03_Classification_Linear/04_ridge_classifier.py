"""
Ridge Classifier
================
Converts the target to {-1, 1} and treats it as a regression problem
with L2 regularization. Classifies by the sign of the prediction.

Use when:  Fast multi-class classification; large feature spaces.
Pros:      Very fast; no iterative optimization; handles many classes well.
Cons:      Linear boundary only; no probability estimates.
"""

import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.datasets import load_wine
from sklearn.model_selection import train_test_split, cross_val_score
from sklearn.linear_model import RidgeClassifier
from sklearn.preprocessing import StandardScaler
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix

data = load_wine()
X, y = data.data, data.target

print("=" * 60)
print("RIDGE CLASSIFIER")
print("=" * 60)

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
scaler = StandardScaler()
X_train_s = scaler.fit_transform(X_train)
X_test_s = scaler.transform(X_test)

alphas = [0.01, 0.1, 1.0, 10.0, 100.0]
results = {}
for a in alphas:
    model = RidgeClassifier(alpha=a)
    scores = cross_val_score(model, X_train_s, y_train, cv=5)
    results[a] = scores.mean()
    print(f"  alpha={a:<6}: CV Accuracy={scores.mean():.4f} (+/- {scores.std():.4f})")

best_alpha = max(results, key=results.get)
model = RidgeClassifier(alpha=best_alpha)
model.fit(X_train_s, y_train)
y_pred = model.predict(X_test_s)

print(f"\nBest alpha: {best_alpha}")
print(f"\n{classification_report(y_test, y_pred, target_names=data.target_names)}")

fig, axes = plt.subplots(1, 2, figsize=(14, 5))

axes[0].bar([str(a) for a in alphas], [results[a] for a in alphas], color="steelblue")
axes[0].set_xlabel("Alpha")
axes[0].set_ylabel("CV Accuracy")
axes[0].set_title("Ridge Classifier: Alpha Tuning")

cm = confusion_matrix(y_test, y_pred)
sns.heatmap(cm, annot=True, fmt="d", cmap="Blues", ax=axes[1],
            xticklabels=data.target_names, yticklabels=data.target_names)
axes[1].set_title(f"Confusion Matrix (alpha={best_alpha})")

plt.tight_layout()
plt.savefig("03_Classification_Linear/ridge_classifier_plot.png", dpi=150)
plt.close()

print(f"\n--- Key Takeaways ---")
print(f"- Ridge Classifier: {accuracy_score(y_test, y_pred)*100:.1f}% accuracy")
print(f"- Fastest linear classifier (closed-form solution, no iterations).")
