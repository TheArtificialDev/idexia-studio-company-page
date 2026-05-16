"""
Voting Classifier
=================
Combines predictions from multiple different classifiers using
majority vote (hard) or averaged probabilities (soft).

Use when:  You have diverse models that make different kinds of errors.
Pros:      Simple; often beats individual models; diverse error correction.
Cons:      Only as good as the weakest model; no learning from combination.
"""

import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.datasets import load_breast_cancer
from sklearn.model_selection import train_test_split, cross_val_score
from sklearn.ensemble import VotingClassifier, RandomForestClassifier, GradientBoostingClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.svm import SVC
from sklearn.preprocessing import StandardScaler
from sklearn.pipeline import make_pipeline
from sklearn.metrics import accuracy_score, confusion_matrix

data = load_breast_cancer()
X, y = data.data, data.target

print("=" * 60)
print("VOTING CLASSIFIER")
print("=" * 60)

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

estimators = [
    ("lr", make_pipeline(StandardScaler(), LogisticRegression(max_iter=10000))),
    ("rf", RandomForestClassifier(n_estimators=100, random_state=42)),
    ("svc", make_pipeline(StandardScaler(), SVC(probability=True, random_state=42))),
    ("gb", GradientBoostingClassifier(n_estimators=100, random_state=42)),
]

results = {}
for name, est in estimators:
    est.fit(X_train, y_train)
    acc = accuracy_score(y_test, est.predict(X_test))
    results[name] = acc
    print(f"  {name.upper():<4}: {acc*100:.1f}%")

voting = VotingClassifier(estimators=estimators, voting="soft")
voting.fit(X_train, y_train)
y_pred = voting.predict(X_test)
voting_acc = accuracy_score(y_test, y_pred)
results["Voting"] = voting_acc
print(f"\n  VOTE: {voting_acc*100:.1f}%")

fig, axes = plt.subplots(1, 2, figsize=(14, 5))

names = list(results.keys())
accs = [results[n]*100 for n in names]
colors = ["#90CAF9"]*len(estimators) + ["#4CAF50"]
axes[0].bar(names, accs, color=colors)
axes[0].set_ylabel("Accuracy (%)")
axes[0].set_title("Individual Models vs Voting Ensemble")

cm = confusion_matrix(y_test, y_pred)
sns.heatmap(cm, annot=True, fmt="d", cmap="Blues", ax=axes[1],
            xticklabels=data.target_names, yticklabels=data.target_names)
axes[1].set_title("Voting Ensemble Confusion Matrix")

plt.tight_layout()
plt.savefig("07_Ensemble_Stacking_Voting/voting_classifier_plot.png", dpi=150)
plt.close()

print(f"\n--- Key Takeaways ---")
print(f"- Voting combines {len(estimators)} diverse models.")
print(f"- Ensemble accuracy: {voting_acc*100:.1f}% (often >= best individual).")
