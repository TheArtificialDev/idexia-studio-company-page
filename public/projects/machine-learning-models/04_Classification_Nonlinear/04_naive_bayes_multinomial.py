"""
Multinomial Naive Bayes
=======================
Naive Bayes variant designed for discrete/count features (e.g., word counts).
Uses Multinomial distribution to model feature likelihoods.

Use when:  Text classification; count-based features.
Pros:      Fast; effective for text/NLP; handles high dimensions.
Cons:      Requires non-negative features; independence assumption.
"""

import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.datasets import load_digits
from sklearn.model_selection import train_test_split
from sklearn.naive_bayes import MultinomialNB
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix

data = load_digits()
X, y = data.data, data.target

print("=" * 60)
print("MULTINOMIAL NAIVE BAYES")
print("=" * 60)
print(f"Dataset: Digits (8x8 pixel images, 10 classes)")

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

alphas = [0.01, 0.1, 0.5, 1.0, 5.0]
results = {}
for a in alphas:
    model = MultinomialNB(alpha=a)
    model.fit(X_train, y_train)
    acc = accuracy_score(y_test, model.predict(X_test))
    results[a] = acc
    print(f"  alpha={a:<5}: Accuracy={acc*100:.1f}%")

best_alpha = max(results, key=results.get)
model = MultinomialNB(alpha=best_alpha).fit(X_train, y_train)
y_pred = model.predict(X_test)

print(f"\nBest alpha: {best_alpha}")
print(f"\n{classification_report(y_test, y_pred)}")

fig, axes = plt.subplots(1, 2, figsize=(14, 5))

cm = confusion_matrix(y_test, y_pred)
sns.heatmap(cm, annot=True, fmt="d", cmap="Reds", ax=axes[0])
axes[0].set_title("Confusion Matrix (Digits)")
axes[0].set_xlabel("Predicted")
axes[0].set_ylabel("Actual")

axes[1].bar([str(a) for a in alphas], [results[a]*100 for a in alphas], color="coral")
axes[1].set_xlabel("Smoothing Alpha")
axes[1].set_ylabel("Accuracy (%)")
axes[1].set_title("Alpha Tuning")

plt.tight_layout()
plt.savefig("04_Classification_Nonlinear/multinomial_nb_plot.png", dpi=150)
plt.close()

print(f"\n--- Key Takeaways ---")
print(f"- MultinomialNB is the go-to for text/count data classification.")
print(f"- Alpha smoothing prevents zero-probability issues.")
