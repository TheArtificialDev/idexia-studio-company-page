"""
LightGBM Classifier
====================
Light Gradient Boosting Machine — uses leaf-wise tree growth (vs level-wise)
for faster training. Histogram-based splitting for efficiency.

Use when:  Large datasets; need speed + accuracy.
Pros:      Very fast; handles large datasets; categorical features.
Cons:      Can overfit on small datasets; less intuitive parameters.
"""

import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.datasets import load_breast_cancer
from sklearn.model_selection import train_test_split
from lightgbm import LGBMClassifier
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix

data = load_breast_cancer()
X, y = data.data, data.target

print("=" * 60)
print("LIGHTGBM CLASSIFIER")
print("=" * 60)

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

model = LGBMClassifier(n_estimators=200, learning_rate=0.1, max_depth=-1,
                        num_leaves=31, random_state=42, verbosity=-1)
model.fit(X_train, y_train, eval_set=[(X_test, y_test)])
y_pred = model.predict(X_test)

acc = accuracy_score(y_test, y_pred)
print(f"\nAccuracy: {acc*100:.1f}%")
print(f"\n{classification_report(y_test, y_pred, target_names=data.target_names)}")

fig, axes = plt.subplots(1, 2, figsize=(14, 5))

importance = model.feature_importances_
top_idx = importance.argsort()[-10:]
axes[0].barh([data.feature_names[i] for i in top_idx], importance[top_idx], color="#76FF03")
axes[0].set_title("LightGBM — Top Feature Importances")

cm = confusion_matrix(y_test, y_pred)
sns.heatmap(cm, annot=True, fmt="d", cmap="Greens", ax=axes[1],
            xticklabels=data.target_names, yticklabels=data.target_names)
axes[1].set_title(f"Confusion Matrix (Acc={acc*100:.1f}%)")

plt.tight_layout()
plt.savefig("06_Ensemble_Boosting/lightgbm_classifier_plot.png", dpi=150)
plt.close()

print(f"\n--- Key Takeaways ---")
print(f"- LightGBM: Fastest boosting library. Leaf-wise growth.")
print(f"- Accuracy: {acc*100:.1f}%")
