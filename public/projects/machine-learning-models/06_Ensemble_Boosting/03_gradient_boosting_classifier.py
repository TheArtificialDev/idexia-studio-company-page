"""
Gradient Boosting Classifier
=============================
Builds trees sequentially, each fitting the negative gradient (residuals)
of the loss function. More powerful than AdaBoost.

Use when:  Tabular data; need high accuracy; medium datasets.
Pros:      Very accurate; handles mixed features; feature importance.
Cons:      Slower to train; can overfit without tuning.
"""

import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.datasets import load_breast_cancer
from sklearn.model_selection import train_test_split
from sklearn.ensemble import GradientBoostingClassifier
from sklearn.metrics import accuracy_score, confusion_matrix

data = load_breast_cancer()
X, y = data.data, data.target

print("=" * 60)
print("GRADIENT BOOSTING CLASSIFIER")
print("=" * 60)

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

model = GradientBoostingClassifier(n_estimators=200, learning_rate=0.1,
                                    max_depth=3, random_state=42)
model.fit(X_train, y_train)
y_pred = model.predict(X_test)
acc = accuracy_score(y_test, y_pred)

print(f"\nAccuracy: {acc*100:.1f}%")

fig, axes = plt.subplots(1, 3, figsize=(18, 5))

staged_acc = [accuracy_score(y_test, p) for p in model.staged_predict(X_test)]
axes[0].plot(range(1, len(staged_acc)+1), [a*100 for a in staged_acc])
axes[0].set_xlabel("Number of Trees")
axes[0].set_ylabel("Accuracy (%)")
axes[0].set_title("Learning Progress")

importance = model.feature_importances_
top_idx = importance.argsort()[-10:]
axes[1].barh([data.feature_names[i] for i in top_idx], importance[top_idx], color="#FF9800")
axes[1].set_title("Top 10 Feature Importances")

cm = confusion_matrix(y_test, y_pred)
sns.heatmap(cm, annot=True, fmt="d", cmap="YlOrRd", ax=axes[2],
            xticklabels=data.target_names, yticklabels=data.target_names)
axes[2].set_title("Confusion Matrix")

plt.tight_layout()
plt.savefig("06_Ensemble_Boosting/gradient_boosting_classifier_plot.png", dpi=150)
plt.close()

print(f"\n--- Key Takeaways ---")
print(f"- Gradient Boosting is often the best performer on tabular data.")
print(f"- Staged predictions show how accuracy improves with more trees.")
