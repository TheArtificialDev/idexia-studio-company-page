"""
Bagging Classifier
==================
General-purpose bagging that wraps any base estimator.
Trains each copy on a random bootstrap sample.

Use when:  You want to reduce variance of an unstable classifier.
Pros:      Generic — works with any base model; reduces overfitting.
Cons:      Added complexity; all models are the same type.
"""

import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.datasets import load_breast_cancer
from sklearn.model_selection import train_test_split
from sklearn.ensemble import BaggingClassifier
from sklearn.tree import DecisionTreeClassifier
from sklearn.metrics import accuracy_score, confusion_matrix

data = load_breast_cancer()
X, y = data.data, data.target

print("=" * 60)
print("BAGGING CLASSIFIER")
print("=" * 60)

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

single_tree = DecisionTreeClassifier(random_state=42).fit(X_train, y_train)
single_acc = accuracy_score(y_test, single_tree.predict(X_test))

model = BaggingClassifier(estimator=DecisionTreeClassifier(), n_estimators=100,
                          random_state=42, oob_score=True)
model.fit(X_train, y_train)
y_pred = model.predict(X_test)
bagging_acc = accuracy_score(y_test, y_pred)

print(f"\nSingle Tree:      {single_acc*100:.1f}%")
print(f"Bagging (100 trees): {bagging_acc*100:.1f}%")
print(f"OOB Score:        {model.oob_score_*100:.1f}%")

fig, axes = plt.subplots(1, 2, figsize=(14, 5))

axes[0].bar(["Single Tree", "Bagging (100)"], [single_acc*100, bagging_acc*100],
           color=["#FF5722", "#4CAF50"])
axes[0].set_ylabel("Accuracy (%)")
axes[0].set_title("Single Tree vs Bagging")
axes[0].set_ylim(85, 100)

cm = confusion_matrix(y_test, y_pred)
sns.heatmap(cm, annot=True, fmt="d", cmap="Blues", ax=axes[1],
            xticklabels=data.target_names, yticklabels=data.target_names)
axes[1].set_title("Bagging Confusion Matrix")

plt.tight_layout()
plt.savefig("05_Ensemble_Bagging/bagging_classifier_plot.png", dpi=150)
plt.close()

print(f"\n--- Key Takeaways ---")
print(f"- Bagging reduced single tree variance: {single_acc*100:.1f}% -> {bagging_acc*100:.1f}%.")
