"""
Gaussian Naive Bayes
====================
Applies Bayes' theorem with the assumption that features are independent
and normally distributed within each class.

Use when:  Quick baseline; text classification; independent features.
Pros:      Extremely fast; works well with small datasets.
Cons:      Independence assumption rarely holds; poor with correlated features.
"""

import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.datasets import load_iris
from sklearn.model_selection import train_test_split
from sklearn.naive_bayes import GaussianNB
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix

data = load_iris()
X, y = data.data, data.target

print("=" * 60)
print("GAUSSIAN NAIVE BAYES")
print("=" * 60)

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

model = GaussianNB()
model.fit(X_train, y_train)
y_pred = model.predict(X_test)
y_prob = model.predict_proba(X_test)

print(f"\n{classification_report(y_test, y_pred, target_names=data.target_names)}")
print(f"Class priors: {model.class_prior_.round(3)}")
print(f"Class means shape: {model.theta_.shape}")

fig, axes = plt.subplots(1, 2, figsize=(14, 5))

cm = confusion_matrix(y_test, y_pred)
sns.heatmap(cm, annot=True, fmt="d", cmap="Greens", ax=axes[0],
            xticklabels=data.target_names, yticklabels=data.target_names)
axes[0].set_title("Confusion Matrix")

# Predicted probabilities
for i, name in enumerate(data.target_names):
    mask = y_test == i
    axes[1].scatter(y_prob[mask, i], [name]*mask.sum(), alpha=0.5, s=30)
axes[1].set_xlabel("Predicted Probability for True Class")
axes[1].set_title("Prediction Confidence")

plt.tight_layout()
plt.savefig("04_Classification_Nonlinear/gaussian_nb_plot.png", dpi=150)
plt.close()

print(f"\n--- Key Takeaways ---")
print(f"- GaussianNB: {accuracy_score(y_test, y_pred)*100:.1f}% accuracy with zero tuning.")
print(f"- Training time is essentially instant (just computes means/variances).")
