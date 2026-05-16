"""
Linear Discriminant Analysis (LDA)
===================================
Projects data onto a lower-dimensional space that maximizes class separation.
Assumes features are normally distributed with equal covariance per class.

Use when:  Multi-class classification; also useful for dimensionality reduction.
Pros:      Fast; doubles as dimensionality reduction; stable.
Cons:      Assumes normal distribution; linear boundaries only.
"""

import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.datasets import load_wine
from sklearn.model_selection import train_test_split
from sklearn.discriminant_analysis import LinearDiscriminantAnalysis
from sklearn.preprocessing import StandardScaler
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix

data = load_wine()
X, y = data.data, data.target

print("=" * 60)
print("LINEAR DISCRIMINANT ANALYSIS (LDA)")
print("=" * 60)

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
scaler = StandardScaler()
X_train_s = scaler.fit_transform(X_train)
X_test_s = scaler.transform(X_test)

model = LinearDiscriminantAnalysis()
model.fit(X_train_s, y_train)
y_pred = model.predict(X_test_s)

print(f"\n{classification_report(y_test, y_pred, target_names=data.target_names)}")
print(f"Explained variance ratio: {model.explained_variance_ratio_}")

# Project to 2D for visualization
X_lda = model.transform(X_test_s)

fig, axes = plt.subplots(1, 2, figsize=(14, 5))

for cls in np.unique(y_test):
    mask = y_test == cls
    axes[0].scatter(X_lda[mask, 0], X_lda[mask, 1], label=data.target_names[cls], alpha=0.7)
axes[0].set_xlabel("LD1")
axes[0].set_ylabel("LD2")
axes[0].set_title("LDA Projection (2D)")
axes[0].legend()

cm = confusion_matrix(y_test, y_pred)
sns.heatmap(cm, annot=True, fmt="d", cmap="Greens", ax=axes[1],
            xticklabels=data.target_names, yticklabels=data.target_names)
axes[1].set_title("Confusion Matrix")

plt.tight_layout()
plt.savefig("03_Classification_Linear/lda_plot.png", dpi=150)
plt.close()

print(f"\n--- Key Takeaways ---")
print(f"- LDA achieves {accuracy_score(y_test, y_pred)*100:.1f}% accuracy on Wine.")
print(f"- Projects 13 features into {len(model.explained_variance_ratio_)} discriminant axes.")
print(f"- Also useful for visualization / dimensionality reduction.")
