"""
MLP (Neural Network) Classifier
================================
Multi-layer perceptron with backpropagation for classification.

Use when:  Complex nonlinear patterns; sufficient training data.
Pros:      Universal approximator; handles complex boundaries.
Cons:      Slow to train; many hyperparameters; needs scaling.
"""

import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.datasets import load_digits
from sklearn.model_selection import train_test_split
from sklearn.neural_network import MLPClassifier
from sklearn.preprocessing import StandardScaler
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix

data = load_digits()
X, y = data.data, data.target

print("=" * 60)
print("MLP (NEURAL NETWORK) CLASSIFIER")
print("=" * 60)

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
scaler = StandardScaler()
X_train_s = scaler.fit_transform(X_train)
X_test_s = scaler.transform(X_test)

model = MLPClassifier(hidden_layer_sizes=(128, 64), max_iter=300,
                      random_state=42, early_stopping=True)
model.fit(X_train_s, y_train)
y_pred = model.predict(X_test_s)

print(f"\n{classification_report(y_test, y_pred)}")
print(f"Epochs trained: {model.n_iter_}")

fig, axes = plt.subplots(1, 2, figsize=(14, 5))

axes[0].plot(model.loss_curve_, label="Training Loss")
if hasattr(model, 'validation_scores_') and model.validation_scores_:
    axes[0].plot(model.validation_scores_, label="Validation Score")
axes[0].set_xlabel("Epoch")
axes[0].set_ylabel("Loss / Score")
axes[0].set_title("Learning Curve")
axes[0].legend()

cm = confusion_matrix(y_test, y_pred)
sns.heatmap(cm, annot=True, fmt="d", cmap="Blues", ax=axes[1])
axes[1].set_title(f"Confusion Matrix (Acc={accuracy_score(y_test, y_pred)*100:.1f}%)")

plt.tight_layout()
plt.savefig("04_Classification_Nonlinear/mlp_classifier_plot.png", dpi=150)
plt.close()

print(f"\n--- Key Takeaways ---")
print(f"- MLP achieves {accuracy_score(y_test, y_pred)*100:.1f}% on 10-class digit recognition.")
print(f"- Architecture: input(64) -> 128 -> 64 -> output(10)")
