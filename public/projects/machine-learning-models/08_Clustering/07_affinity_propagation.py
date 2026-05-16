"""
Affinity Propagation
====================
Clusters data by passing messages between pairs of data points until
convergence. Each point votes for its "exemplar" (cluster center).

Use when:  Unknown number of clusters; want data-point exemplars.
Pros:      No need to specify k; cluster centers are actual data points.
Cons:      Slow O(n^2); sensitive to damping and preference params.
"""

import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from sklearn.datasets import make_blobs
from sklearn.cluster import AffinityPropagation
from sklearn.metrics import silhouette_score

X, y_true = make_blobs(n_samples=300, centers=4, cluster_std=0.8, random_state=42)

print("=" * 60)
print("AFFINITY PROPAGATION")
print("=" * 60)

model = AffinityPropagation(damping=0.7, random_state=42)
labels = model.fit_predict(X)
centers = model.cluster_centers_
n_clusters = len(centers)
sil = silhouette_score(X, labels)

print(f"Clusters found: {n_clusters}")
print(f"Silhouette: {sil:.4f}")

fig, ax = plt.subplots(figsize=(8, 6))
ax.scatter(X[:, 0], X[:, 1], c=labels, cmap="viridis", s=20, alpha=0.7)
ax.scatter(centers[:, 0], centers[:, 1], c="red", s=150, marker="D",
           edgecolors="black", label="Exemplars")
ax.set_title(f"Affinity Propagation ({n_clusters} clusters, Sil={sil:.3f})")
ax.legend()

plt.tight_layout()
plt.savefig("08_Clustering/affinity_propagation_plot.png", dpi=150)
plt.close()

print(f"\n--- Key Takeaways ---")
print(f"- Exemplars (cluster centers) are actual data points.")
print(f"- No need to specify k — it's determined by the algorithm.")
