"""
Logistic Regression
===================
Despite the name, this is a classification algorithm. Uses the logistic
(sigmoid) function to model the probability of class membership.

Use when:  Binary or multi-class classification; need probabilities.
Pros:      Fast; interpretable; outputs probabilities.
Cons:      Assumes linear decision boundary.
"""

import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.datasets import load_breast_cancer
from sklearn.model_selection import train_test_split, cross_val_score
from sklearn.linear_model import LogisticRegression
from sklearn.preprocessing import StandardScaler
from sklearn.metrics import (accuracy_score, precision_score, recall_score,
                             f1_score, confusion_matrix, classification_report,
                             roc_curve, auc)

data = load_breast_cancer()
X, y = data.data, data.target
feature_names = data.feature_names

print("=" * 60)
print("LOGISTIC REGRESSION")
print("=" * 60)
print(f"Classes: {data.target_names}")
print(f"Samples: {len(y)} | Features: {X.shape[1]}")

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
scaler = StandardScaler()
X_train_s = scaler.fit_transform(X_train)
X_test_s = scaler.transform(X_test)

model = LogisticRegression(max_iter=10000, random_state=42)
model.fit(X_train_s, y_train)
y_pred = model.predict(X_test_s)
y_prob = model.predict_proba(X_test_s)[:, 1]

print(f"\n{classification_report(y_test, y_pred, target_names=data.target_names)}")

cv_scores = cross_val_score(model, X_train_s, y_train, cv=5, scoring="accuracy")
print(f"Cross-val accuracy: {cv_scores.mean():.4f} (+/- {cv_scores.std():.4f})")

fig, axes = plt.subplots(1, 3, figsize=(18, 5))

# Confusion matrix
cm = confusion_matrix(y_test, y_pred)
sns.heatmap(cm, annot=True, fmt="d", cmap="Blues", ax=axes[0],
            xticklabels=data.target_names, yticklabels=data.target_names)
axes[0].set_xlabel("Predicted")
axes[0].set_ylabel("Actual")
axes[0].set_title("Confusion Matrix")

# ROC curve
fpr, tpr, _ = roc_curve(y_test, y_prob)
roc_auc = auc(fpr, tpr)
axes[1].plot(fpr, tpr, "b-", lw=2, label=f"AUC = {roc_auc:.3f}")
axes[1].plot([0, 1], [0, 1], "r--")
axes[1].set_xlabel("False Positive Rate")
axes[1].set_ylabel("True Positive Rate")
axes[1].set_title("ROC Curve")
axes[1].legend()

# Top feature importances
importance = np.abs(model.coef_[0])
top_idx = importance.argsort()[-10:]
axes[2].barh([feature_names[i] for i in top_idx], importance[top_idx])
axes[2].set_xlabel("|Coefficient|")
axes[2].set_title("Top 10 Feature Importances")

plt.tight_layout()
plt.savefig("03_Classification_Linear/logistic_regression_plot.png", dpi=150)
plt.close()

print(f"\n--- Key Takeaways ---")
print(f"- Accuracy: {accuracy_score(y_test, y_pred)*100:.1f}%")
print(f"- AUC-ROC: {roc_auc:.4f}")
print(f"- Logistic regression is a strong baseline for binary classification.")
