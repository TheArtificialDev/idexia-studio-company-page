"""
Quadratic Discriminant Analysis (QDA)
=====================================
Like LDA but allows each class to have its own covariance matrix,
enabling quadratic (curved) decision boundaries.

Use when:  Classes have different spreads/shapes; nonlinear boundaries needed.
Pros:      More flexible than LDA; captures class-specific variance.
Cons:      More parameters to estimate; can overfit with small samples.
"""

import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.datasets import load_wine
from sklearn.model_selection import train_test_split
from sklearn.discriminant_analysis import QuadraticDiscriminantAnalysis, LinearDiscriminantAnalysis
from sklearn.preprocessing import StandardScaler
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix

data = load_wine()
X, y = data.data, data.target

print("=" * 60)
print("QUADRATIC DISCRIMINANT ANALYSIS (QDA)")
print("=" * 60)

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
scaler = StandardScaler()
X_train_s = scaler.fit_transform(X_train)
X_test_s = scaler.transform(X_test)

lda = LinearDiscriminantAnalysis().fit(X_train_s, y_train)
qda = QuadraticDiscriminantAnalysis().fit(X_train_s, y_train)

lda_acc = accuracy_score(y_test, lda.predict(X_test_s))
qda_acc = accuracy_score(y_test, qda.predict(X_test_s))
y_pred = qda.predict(X_test_s)

print(f"\nLDA accuracy: {lda_acc*100:.1f}%")
print(f"QDA accuracy: {qda_acc*100:.1f}%")
print(f"\n{classification_report(y_test, y_pred, target_names=data.target_names)}")

fig, axes = plt.subplots(1, 2, figsize=(14, 5))

axes[0].bar(["LDA", "QDA"], [lda_acc*100, qda_acc*100], color=["#2196F3", "#FF9800"])
axes[0].set_ylabel("Accuracy (%)")
axes[0].set_title("LDA vs QDA Comparison")
axes[0].set_ylim(80, 105)

cm = confusion_matrix(y_test, y_pred)
sns.heatmap(cm, annot=True, fmt="d", cmap="Purples", ax=axes[1],
            xticklabels=data.target_names, yticklabels=data.target_names)
axes[1].set_title("QDA Confusion Matrix")

plt.tight_layout()
plt.savefig("04_Classification_Nonlinear/qda_plot.png", dpi=150)
plt.close()

print(f"\n--- Key Takeaways ---")
print(f"- QDA allows curved decision boundaries (vs LDA's straight lines).")
print(f"- Each class gets its own covariance matrix.")
