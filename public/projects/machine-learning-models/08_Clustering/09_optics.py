"""
OPTICS (Ordering Points To Identify Clustering Structure)
==========================================================
Similar to DBSCAN but handles clusters of varying densities.
Produces a reachability plot to understand cluster structure.

Use when:  Clusters of varying densities; want to explore structure.
Pros:      Handles varying density; less sensitive to parameters than DBSCAN.
Cons:      Slower than DBSCAN; harder to interpret parameters.
"""

import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from sklearn.datasets import make_blobs
from sklearn.cluster import OPTICS
from sklearn.metrics import silhouette_score

# Create blobs with varying density
centers = [[0, 0], [5, 5], [10, 0]]
stds = [0.5, 1.5, 0.8]
X, y_true = make_blobs(n_samples=[200, 300, 150], centers=centers,
                        cluster_std=stds, random_state=42)

print("=" * 60)
print("OPTICS CLUSTERING")
print("=" * 60)

model = OPTICS(min_samples=10, xi=0.05, min_cluster_size=0.05)
labels = model.fit_predict(X)

n_clusters = len(set(labels)) - (1 if -1 in labels else 0)
n_noise = list(labels).count(-1)
print(f"Clusters: {n_clusters}, Noise: {n_noise}")

fig, axes = plt.subplots(1, 2, figsize=(14, 5))

# Reachability plot
reachability = model.reachability_[model.ordering_]
axes[0].plot(reachability, "b-", linewidth=0.5)
axes[0].set_xlabel("Point Index (ordered)")
axes[0].set_ylabel("Reachability Distance")
axes[0].set_title("OPTICS Reachability Plot")

# Cluster scatter
mask = labels != -1
axes[1].scatter(X[mask, 0], X[mask, 1], c=labels[mask], cmap="viridis", s=20)
axes[1].scatter(X[~mask, 0], X[~mask, 1], c="red", s=10, marker="x", label="Noise")
axes[1].set_title(f"OPTICS ({n_clusters} clusters)")
axes[1].legend()

plt.tight_layout()
plt.savefig("08_Clustering/optics_plot.png", dpi=150)
plt.close()

print(f"\n--- Key Takeaways ---")
print(f"- OPTICS handles varying-density clusters better than DBSCAN.")
print(f"- Reachability plot reveals hierarchical cluster structure.")
