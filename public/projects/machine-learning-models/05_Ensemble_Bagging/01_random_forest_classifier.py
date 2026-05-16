"""
Random Forest Classifier
=========================
An ensemble of decision trees, each trained on a bootstrap sample with
random feature subsets. Final prediction by majority vote.

Use when:  General-purpose classification; need feature importance.
Pros:      Robust; handles overfitting; feature importance; parallelizable.
Cons:      Less interpretable than single tree; memory intensive.
"""

import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.datasets import load_breast_cancer
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix

data = load_breast_cancer()
X, y = data.data, data.target

print("=" * 60)
print("RANDOM FOREST CLASSIFIER")
print("=" * 60)

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

n_trees_list = [10, 50, 100, 200, 500]
results = {}
for n in n_trees_list:
    model = RandomForestClassifier(n_estimators=n, random_state=42, oob_score=True)
    model.fit(X_train, y_train)
    acc = accuracy_score(y_test, model.predict(X_test))
    results[n] = {"acc": acc, "oob": model.oob_score_, "model": model}
    print(f"  n_trees={n:<4}: Test Acc={acc*100:.1f}%, OOB={model.oob_score_*100:.1f}%")

best_n = max(results, key=lambda k: results[k]["acc"])
best_model = results[best_n]["model"]
y_pred = best_model.predict(X_test)

fig, axes = plt.subplots(1, 3, figsize=(18, 5))

axes[0].plot(n_trees_list, [results[n]["acc"] for n in n_trees_list], "b-o", label="Test")
axes[0].plot(n_trees_list, [results[n]["oob"] for n in n_trees_list], "r-o", label="OOB")
axes[0].set_xlabel("Number of Trees")
axes[0].set_ylabel("Accuracy")
axes[0].set_title("Performance vs Number of Trees")
axes[0].legend()

importance = best_model.feature_importances_
top_idx = importance.argsort()[-10:]
axes[1].barh([data.feature_names[i] for i in top_idx], importance[top_idx], color="#4CAF50")
axes[1].set_title("Top 10 Feature Importances")

cm = confusion_matrix(y_test, y_pred)
sns.heatmap(cm, annot=True, fmt="d", cmap="Greens", ax=axes[2],
            xticklabels=data.target_names, yticklabels=data.target_names)
axes[2].set_title("Confusion Matrix")

plt.tight_layout()
plt.savefig("05_Ensemble_Bagging/random_forest_classifier_plot.png", dpi=150)
plt.close()

print(f"\n--- Key Takeaways ---")
print(f"- Random Forest: {accuracy_score(y_test, y_pred)*100:.1f}% accuracy.")
print(f"- OOB score provides free cross-validation estimate.")
print(f"- Most important feature: {data.feature_names[np.argmax(importance)]}")
