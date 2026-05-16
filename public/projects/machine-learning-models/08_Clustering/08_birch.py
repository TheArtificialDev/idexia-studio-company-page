"""
BIRCH (Balanced Iterative Reducing and Clustering using Hierarchies)
====================================================================
Builds a CF-Tree (Clustering Feature Tree) for memory-efficient
clustering. Designed for very large datasets.

Use when:  Very large datasets; memory is a constraint.
Pros:      Memory efficient; single-pass algorithm; scalable.
Cons:      Works best with spherical clusters; may miss non-convex shapes.
"""

import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from sklearn.datasets import make_blobs
from sklearn.cluster import Birch, KMeans
from sklearn.metrics import silhouette_score
import time

X, y_true = make_blobs(n_samples=5000, centers=5, cluster_std=1.0, random_state=42)

print("=" * 60)
print("BIRCH CLUSTERING")
print("=" * 60)

t0 = time.time()
km = KMeans(n_clusters=5, random_state=42, n_init=10).fit(X)
km_time = time.time() - t0

t0 = time.time()
birch = Birch(n_clusters=5, threshold=0.5).fit(X)
birch_time = time.time() - t0

km_sil = silhouette_score(X, km.labels_)
birch_sil = silhouette_score(X, birch.labels_)

print(f"K-Means:  Sil={km_sil:.4f}, Time={km_time:.3f}s")
print(f"BIRCH:    Sil={birch_sil:.4f}, Time={birch_time:.3f}s")

fig, axes = plt.subplots(1, 2, figsize=(14, 5))
axes[0].scatter(X[:, 0], X[:, 1], c=km.labels_, cmap="viridis", s=5, alpha=0.5)
axes[0].set_title(f"K-Means (Sil={km_sil:.3f})")

axes[1].scatter(X[:, 0], X[:, 1], c=birch.labels_, cmap="viridis", s=5, alpha=0.5)
axes[1].set_title(f"BIRCH (Sil={birch_sil:.3f})")

plt.tight_layout()
plt.savefig("08_Clustering/birch_plot.png", dpi=150)
plt.close()

print(f"\n--- Key Takeaways ---")
print(f"- BIRCH is designed for large-scale streaming data.")
print(f"- Uses CF-Tree for memory-efficient incremental clustering.")
