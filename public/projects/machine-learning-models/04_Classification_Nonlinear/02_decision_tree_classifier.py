"""
Decision Tree Classifier
========================
Builds a tree structure by recursively splitting on features that
maximize information gain (or Gini impurity reduction).

Use when:  Need interpretable model; mixed feature types.
Pros:      Interpretable; no scaling needed; handles interactions.
Cons:      Overfits easily; high variance; greedy splits.
"""

import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.datasets import load_iris
from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier, plot_tree
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix

data = load_iris()
X, y = data.data, data.target

print("=" * 60)
print("DECISION TREE CLASSIFIER")
print("=" * 60)

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

depths = [2, 3, 5, None]
results = {}
for d in depths:
    model = DecisionTreeClassifier(max_depth=d, random_state=42)
    model.fit(X_train, y_train)
    acc_train = accuracy_score(y_train, model.predict(X_train))
    acc_test = accuracy_score(y_test, model.predict(X_test))
    results[str(d)] = {"train": acc_train, "test": acc_test, "model": model}
    print(f"  depth={str(d):>4s}: Train={acc_train*100:.1f}%, Test={acc_test*100:.1f}%")

fig, axes = plt.subplots(1, 2, figsize=(16, 6))

# Tree visualization
best_model = results["3"]["model"]
plot_tree(best_model, feature_names=data.feature_names,
          class_names=data.target_names, filled=True, rounded=True,
          fontsize=8, ax=axes[0])
axes[0].set_title("Decision Tree (depth=3)")

# Depth comparison
y_pred = best_model.predict(X_test)
cm = confusion_matrix(y_test, y_pred)
sns.heatmap(cm, annot=True, fmt="d", cmap="YlOrRd", ax=axes[1],
            xticklabels=data.target_names, yticklabels=data.target_names)
axes[1].set_title("Confusion Matrix (depth=3)")

plt.tight_layout()
plt.savefig("04_Classification_Nonlinear/decision_tree_classifier_plot.png", dpi=150)
plt.close()

print(f"\n--- Key Takeaways ---")
print(f"- Decision trees are the most interpretable ML model (can visualize rules).")
print(f"- Unlimited depth leads to 100% train accuracy (overfitting).")
print(f"- Feature importance: {dict(zip(data.feature_names, best_model.feature_importances_.round(3)))}")
