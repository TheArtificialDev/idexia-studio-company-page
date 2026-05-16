"""
Mini-Batch K-Means
==================
A faster variant of K-Means that uses random mini-batches instead of
the entire dataset for centroid updates. Trades slight accuracy for speed.

Use when:  Large datasets where standard K-Means is too slow.
Pros:      Much faster; similar results to standard K-Means.
Cons:      Slightly worse inertia; results may vary more.
"""

import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from sklearn.datasets import make_blobs
from sklearn.cluster import KMeans, MiniBatchKMeans
from sklearn.metrics import silhouette_score
import time

X, y_true = make_blobs(n_samples=5000, centers=5, cluster_std=1.0, random_state=42)

print("=" * 60)
print("MINI-BATCH K-MEANS")
print("=" * 60)

t0 = time.time()
km = KMeans(n_clusters=5, random_state=42, n_init=10).fit(X)
km_time = time.time() - t0

t0 = time.time()
mbkm = MiniBatchKMeans(n_clusters=5, random_state=42, batch_size=100).fit(X)
mbkm_time = time.time() - t0

km_sil = silhouette_score(X, km.labels_)
mbkm_sil = silhouette_score(X, mbkm.labels_)

print(f"\nK-Means:       Silhouette={km_sil:.4f}, Time={km_time:.3f}s")
print(f"MiniBatch-KM:  Silhouette={mbkm_sil:.4f}, Time={mbkm_time:.3f}s")
print(f"Speedup: {km_time/mbkm_time:.1f}x")

fig, axes = plt.subplots(1, 2, figsize=(14, 5))

axes[0].scatter(X[:, 0], X[:, 1], c=km.labels_, cmap="viridis", s=5, alpha=0.5)
axes[0].scatter(km.cluster_centers_[:, 0], km.cluster_centers_[:, 1], c="red", s=100, marker="X")
axes[0].set_title(f"K-Means (Sil={km_sil:.3f}, {km_time:.3f}s)")

axes[1].scatter(X[:, 0], X[:, 1], c=mbkm.labels_, cmap="viridis", s=5, alpha=0.5)
axes[1].scatter(mbkm.cluster_centers_[:, 0], mbkm.cluster_centers_[:, 1], c="red", s=100, marker="X")
axes[1].set_title(f"Mini-Batch KM (Sil={mbkm_sil:.3f}, {mbkm_time:.3f}s)")

plt.tight_layout()
plt.savefig("08_Clustering/mini_batch_kmeans_plot.png", dpi=150)
plt.close()

print(f"\n--- Key Takeaways ---")
print(f"- Mini-Batch KM is {km_time/mbkm_time:.1f}x faster with similar quality.")
