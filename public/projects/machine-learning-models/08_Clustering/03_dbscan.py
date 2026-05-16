"""
DBSCAN (Density-Based Spatial Clustering)
==========================================
Groups together points in dense regions and marks points in sparse
regions as outliers. Can find clusters of arbitrary shape.

Use when:  Clusters have irregular shapes; outlier detection needed.
Pros:      No need to specify k; finds arbitrary shapes; identifies outliers.
Cons:      Sensitive to eps and min_samples; struggles with varying density.
"""

import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from sklearn.datasets import make_moons
from sklearn.cluster import DBSCAN, KMeans
from sklearn.preprocessing import StandardScaler
from sklearn.metrics import silhouette_score

X, y_true = make_moons(n_samples=500, noise=0.1, random_state=42)
X = StandardScaler().fit_transform(X)

print("=" * 60)
print("DBSCAN CLUSTERING")
print("=" * 60)

# Compare with K-Means
km = KMeans(n_clusters=2, random_state=42, n_init=10).fit(X)
db = DBSCAN(eps=0.3, min_samples=5).fit(X)

n_clusters = len(set(db.labels_)) - (1 if -1 in db.labels_ else 0)
n_noise = list(db.labels_).count(-1)
print(f"\nDBSCAN: {n_clusters} clusters, {n_noise} noise points")

fig, axes = plt.subplots(1, 3, figsize=(18, 5))

axes[0].scatter(X[:, 0], X[:, 1], c=y_true, cmap="viridis", s=20)
axes[0].set_title("Ground Truth")

axes[1].scatter(X[:, 0], X[:, 1], c=km.labels_, cmap="viridis", s=20)
axes[1].set_title("K-Means (fails on moons)")

colors = db.labels_.copy().astype(float)
colors[db.labels_ == -1] = np.nan
axes[2].scatter(X[db.labels_ != -1, 0], X[db.labels_ != -1, 1],
                c=db.labels_[db.labels_ != -1], cmap="viridis", s=20)
axes[2].scatter(X[db.labels_ == -1, 0], X[db.labels_ == -1, 1],
                c="red", s=20, marker="x", label="Noise")
axes[2].set_title("DBSCAN (handles moons)")
axes[2].legend()

plt.tight_layout()
plt.savefig("08_Clustering/dbscan_plot.png", dpi=150)
plt.close()

print(f"\n--- Key Takeaways ---")
print(f"- DBSCAN excels at non-convex shapes where K-Means fails.")
print(f"- Automatically detects outliers as noise points.")
