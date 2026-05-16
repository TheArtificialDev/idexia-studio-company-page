"""
Gaussian Mixture Model (GMM)
============================
A probabilistic model that assumes data is generated from a mixture of
Gaussian distributions. Provides soft cluster assignments (probabilities).

Use when:  Overlapping clusters; need probability of cluster membership.
Pros:      Soft assignments; flexible cluster shapes; well-grounded theory.
Cons:      Must specify k; can converge to local optima; sensitive to init.
"""

import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from sklearn.datasets import make_blobs
from sklearn.mixture import GaussianMixture
from sklearn.metrics import silhouette_score

X, y_true = make_blobs(n_samples=500, centers=4, cluster_std=[0.8, 1.5, 0.5, 1.2],
                        random_state=42)

print("=" * 60)
print("GAUSSIAN MIXTURE MODEL (GMM)")
print("=" * 60)

# BIC to find optimal k
bics = []
aics = []
K_range = range(2, 8)
for k in K_range:
    gmm = GaussianMixture(n_components=k, random_state=42)
    gmm.fit(X)
    bics.append(gmm.bic(X))
    aics.append(gmm.aic(X))

best_k = list(K_range)[np.argmin(bics)]
model = GaussianMixture(n_components=best_k, random_state=42)
labels = model.fit_predict(X)
probs = model.predict_proba(X)

sil = silhouette_score(X, labels)
print(f"Best k (BIC): {best_k}")
print(f"Silhouette: {sil:.4f}")
print(f"BIC: {model.bic(X):.2f}")

fig, axes = plt.subplots(1, 3, figsize=(18, 5))

axes[0].plot(K_range, bics, "b-o", label="BIC")
axes[0].plot(K_range, aics, "r-o", label="AIC")
axes[0].set_xlabel("Number of Components")
axes[0].set_ylabel("Information Criterion")
axes[0].set_title("Model Selection (BIC/AIC)")
axes[0].legend()

axes[1].scatter(X[:, 0], X[:, 1], c=labels, cmap="viridis", s=20, alpha=0.7)
axes[1].set_title(f"GMM Clustering (k={best_k})")

# Show uncertainty
max_prob = probs.max(axis=1)
sc = axes[2].scatter(X[:, 0], X[:, 1], c=max_prob, cmap="RdYlGn", s=20, vmin=0.5, vmax=1.0)
plt.colorbar(sc, ax=axes[2])
axes[2].set_title("Assignment Confidence")

plt.tight_layout()
plt.savefig("08_Clustering/gaussian_mixture_plot.png", dpi=150)
plt.close()

print(f"\n--- Key Takeaways ---")
print(f"- GMM provides soft assignments (probability per cluster).")
print(f"- BIC/AIC help determine optimal number of components.")
print(f"- More flexible than K-Means (ellipsoidal clusters).")
