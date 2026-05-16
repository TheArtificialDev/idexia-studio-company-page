"""
Mean Shift Clustering
=====================
Iteratively shifts data points toward the mode (peak density) of
the data distribution. Automatically discovers number of clusters.

Use when:  Unknown number of clusters; blob-like clusters.
Pros:      No k needed; finds cluster centers at density peaks.
Cons:      Slow; sensitive to bandwidth parameter.
"""

import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from sklearn.datasets import make_blobs
from sklearn.cluster import MeanShift, estimate_bandwidth
from sklearn.metrics import silhouette_score

X, y_true = make_blobs(n_samples=500, centers=4, cluster_std=1.0, random_state=42)

print("=" * 60)
print("MEAN SHIFT CLUSTERING")
print("=" * 60)

bandwidth = estimate_bandwidth(X, quantile=0.2)
print(f"Estimated bandwidth: {bandwidth:.4f}")

model = MeanShift(bandwidth=bandwidth)
labels = model.fit_predict(X)
n_clusters = len(np.unique(labels))
centers = model.cluster_centers_

sil = silhouette_score(X, labels)
print(f"Clusters found: {n_clusters}")
print(f"Silhouette: {sil:.4f}")

fig, axes = plt.subplots(1, 2, figsize=(14, 5))

axes[0].scatter(X[:, 0], X[:, 1], c=y_true, cmap="viridis", s=20)
axes[0].set_title("Ground Truth")

axes[1].scatter(X[:, 0], X[:, 1], c=labels, cmap="viridis", s=20)
axes[1].scatter(centers[:, 0], centers[:, 1], c="red", s=200, marker="X", label="Centers")
axes[1].set_title(f"Mean Shift ({n_clusters} clusters, Sil={sil:.3f})")
axes[1].legend()

plt.tight_layout()
plt.savefig("08_Clustering/mean_shift_plot.png", dpi=150)
plt.close()

print(f"\n--- Key Takeaways ---")
print(f"- Mean Shift automatically found {n_clusters} clusters (true=4).")
print(f"- Bandwidth controls the resolution of density estimation.")
