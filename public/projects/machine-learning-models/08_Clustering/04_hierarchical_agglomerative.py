"""
Hierarchical Agglomerative Clustering
======================================
Bottom-up approach: starts with each point as its own cluster and
iteratively merges the closest pairs until the desired number is reached.

Use when:  You want to explore hierarchical structure (dendrogram).
Pros:      No need to pre-specify k (use dendrogram); any linkage method.
Cons:      O(n^3) complexity; not scalable to very large datasets.
"""

import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from sklearn.datasets import make_blobs
from sklearn.cluster import AgglomerativeClustering
from scipy.cluster.hierarchy import dendrogram, linkage
from sklearn.metrics import silhouette_score

X, y_true = make_blobs(n_samples=200, centers=4, cluster_std=0.8, random_state=42)

print("=" * 60)
print("HIERARCHICAL AGGLOMERATIVE CLUSTERING")
print("=" * 60)

linkages = ["ward", "complete", "average", "single"]
results = {}
for link in linkages:
    model = AgglomerativeClustering(n_clusters=4, linkage=link)
    labels = model.fit_predict(X)
    sil = silhouette_score(X, labels)
    results[link] = {"labels": labels, "sil": sil}
    print(f"  {link:<10}: Silhouette={sil:.4f}")

fig, axes = plt.subplots(1, 2, figsize=(14, 5))

# Dendrogram
Z = linkage(X, method="ward")
dendrogram(Z, ax=axes[0], truncate_mode="lastp", p=20, leaf_rotation=90)
axes[0].set_title("Dendrogram (Ward Linkage)")
axes[0].set_xlabel("Cluster Size")

# Cluster visualization (best linkage)
best = max(results, key=lambda k: results[k]["sil"])
axes[1].scatter(X[:, 0], X[:, 1], c=results[best]["labels"], cmap="viridis", s=30)
axes[1].set_title(f"Agglomerative ({best}, Sil={results[best]['sil']:.3f})")

plt.tight_layout()
plt.savefig("08_Clustering/hierarchical_plot.png", dpi=150)
plt.close()

print(f"\n--- Key Takeaways ---")
print(f"- Best linkage: {best} (Silhouette={results[best]['sil']:.4f})")
print(f"- Dendrogram helps determine optimal number of clusters visually.")
