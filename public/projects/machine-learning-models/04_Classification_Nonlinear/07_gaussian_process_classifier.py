"""
Gaussian Process Classifier
============================
A non-parametric Bayesian classifier that places a GP prior over
a latent function, then squashes through a link function.

Use when:  Small datasets; need probabilistic predictions.
Pros:      Well-calibrated probabilities; flexible via kernels.
Cons:      Very slow for large datasets; O(n^3) complexity.
"""

import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.datasets import load_iris
from sklearn.model_selection import train_test_split
from sklearn.gaussian_process import GaussianProcessClassifier
from sklearn.gaussian_process.kernels import RBF
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix

data = load_iris()
X, y = data.data, data.target

print("=" * 60)
print("GAUSSIAN PROCESS CLASSIFIER")
print("=" * 60)

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

kernel = 1.0 * RBF(1.0)
model = GaussianProcessClassifier(kernel=kernel, random_state=42)
model.fit(X_train, y_train)
y_pred = model.predict(X_test)
y_prob = model.predict_proba(X_test)

print(f"\n{classification_report(y_test, y_pred, target_names=data.target_names)}")
print(f"Optimized kernel: {model.kernel_}")

fig, axes = plt.subplots(1, 2, figsize=(14, 5))

cm = confusion_matrix(y_test, y_pred)
sns.heatmap(cm, annot=True, fmt="d", cmap="Oranges", ax=axes[0],
            xticklabels=data.target_names, yticklabels=data.target_names)
axes[0].set_title("Confusion Matrix")

# Show prediction confidence
max_probs = y_prob.max(axis=1)
correct = y_pred == y_test
axes[1].hist(max_probs[correct], bins=15, alpha=0.7, label="Correct", color="green")
axes[1].hist(max_probs[~correct], bins=15, alpha=0.7, label="Wrong", color="red")
axes[1].set_xlabel("Max Predicted Probability")
axes[1].set_ylabel("Count")
axes[1].set_title("Prediction Confidence Distribution")
axes[1].legend()

plt.tight_layout()
plt.savefig("04_Classification_Nonlinear/gaussian_process_classifier_plot.png", dpi=150)
plt.close()

print(f"\n--- Key Takeaways ---")
print(f"- GP Classifier: {accuracy_score(y_test, y_pred)*100:.1f}% accuracy.")
print(f"- Provides well-calibrated probability estimates.")
print(f"- Best for small datasets due to computational cost.")
