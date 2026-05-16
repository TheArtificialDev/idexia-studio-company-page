"""
Spectral Clustering
===================
Uses eigenvalues of the similarity matrix to reduce dimensionality,
then applies K-Means in the spectral space. Excellent for non-convex clusters.

Use when:  Non-convex cluster shapes; graph-structured data.
Pros:      Finds non-convex clusters; works on similarity graphs.
Cons:      Slow for large datasets; must specify k.
"""

import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from sklearn.datasets import make_circles
from sklearn.cluster import SpectralClustering, KMeans
from sklearn.metrics import silhouette_score

X, y_true = make_circles(n_samples=500, noise=0.05, factor=0.5, random_state=42)

print("=" * 60)
print("SPECTRAL CLUSTERING")
print("=" * 60)

km = KMeans(n_clusters=2, random_state=42, n_init=10).fit(X)
sc = SpectralClustering(n_clusters=2, affinity="rbf", random_state=42).fit(X)

km_sil = silhouette_score(X, km.labels_)
sc_sil = silhouette_score(X, sc.labels_)

print(f"K-Means Silhouette:  {km_sil:.4f}")
print(f"Spectral Silhouette: {sc_sil:.4f}")

fig, axes = plt.subplots(1, 3, figsize=(18, 5))

axes[0].scatter(X[:, 0], X[:, 1], c=y_true, cmap="viridis", s=20)
axes[0].set_title("Ground Truth (Concentric Circles)")

axes[1].scatter(X[:, 0], X[:, 1], c=km.labels_, cmap="viridis", s=20)
axes[1].set_title(f"K-Means (fails, Sil={km_sil:.3f})")

axes[2].scatter(X[:, 0], X[:, 1], c=sc.labels_, cmap="viridis", s=20)
axes[2].set_title(f"Spectral (succeeds, Sil={sc_sil:.3f})")

plt.tight_layout()
plt.savefig("08_Clustering/spectral_clustering_plot.png", dpi=150)
plt.close()

print(f"\n--- Key Takeaways ---")
print(f"- Spectral clustering solves the concentric circles problem K-Means can't.")
print(f"- Uses graph Laplacian eigenvalues for dimensionality reduction.")
