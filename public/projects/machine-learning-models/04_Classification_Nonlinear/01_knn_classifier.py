"""
K-Nearest Neighbors Classifier
================================
Assigns the class most common among the k nearest training samples.

Use when:  Small/medium datasets; no assumptions about data distribution.
Pros:      Simple; no training phase; works well with clear boundaries.
Cons:      Slow prediction; sensitive to k and feature scaling.
"""

import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.datasets import load_iris
from sklearn.model_selection import train_test_split
from sklearn.neighbors import KNeighborsClassifier
from sklearn.preprocessing import StandardScaler
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix

data = load_iris()
X, y = data.data, data.target

print("=" * 60)
print("K-NEAREST NEIGHBORS CLASSIFIER")
print("=" * 60)

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
scaler = StandardScaler()
X_train_s = scaler.fit_transform(X_train)
X_test_s = scaler.transform(X_test)

k_values = list(range(1, 21))
accuracies = []
for k in k_values:
    model = KNeighborsClassifier(n_neighbors=k)
    model.fit(X_train_s, y_train)
    accuracies.append(accuracy_score(y_test, model.predict(X_test_s)))

best_k = k_values[np.argmax(accuracies)]
model = KNeighborsClassifier(n_neighbors=best_k).fit(X_train_s, y_train)
y_pred = model.predict(X_test_s)

print(f"\nBest k: {best_k}")
print(f"\n{classification_report(y_test, y_pred, target_names=data.target_names)}")

fig, axes = plt.subplots(1, 2, figsize=(14, 5))

axes[0].plot(k_values, accuracies, "b-o", markersize=4)
axes[0].axvline(best_k, color="red", linestyle="--", label=f"Best k={best_k}")
axes[0].set_xlabel("k")
axes[0].set_ylabel("Accuracy")
axes[0].set_title("KNN: Accuracy vs k")
axes[0].legend()

cm = confusion_matrix(y_test, y_pred)
sns.heatmap(cm, annot=True, fmt="d", cmap="YlGn", ax=axes[1],
            xticklabels=data.target_names, yticklabels=data.target_names)
axes[1].set_title("Confusion Matrix")

plt.tight_layout()
plt.savefig("04_Classification_Nonlinear/knn_classifier_plot.png", dpi=150)
plt.close()

print(f"\n--- Key Takeaways ---")
print(f"- KNN achieved {accuracy_score(y_test, y_pred)*100:.1f}% on Iris with k={best_k}.")
