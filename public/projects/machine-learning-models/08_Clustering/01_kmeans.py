"""
K-Means Clustering
==================
Partitions data into k clusters by iteratively assigning points to the
nearest centroid and updating centroids to cluster means.

Use when:  Known number of clusters; roughly spherical clusters.
Pros:      Fast; simple; scalable.
Cons:      Must specify k; assumes spherical clusters; sensitive to init.
"""

import numpy as np
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from sklearn.cluster import KMeans
from sklearn.preprocessing import StandardScaler
from sklearn.metrics import silhouette_score

# Load Mall Customers dataset
df = pd.read_csv("datasets/mall_customers.csv")
X = df[["Annual Income (k$)", "Spending Score (1-100)"]].values

print("=" * 60)
print("K-MEANS CLUSTERING")
print("=" * 60)

scaler = StandardScaler()
X_scaled = scaler.fit_transform(X)

# Elbow method
inertias = []
sil_scores = []
K_range = range(2, 11)
for k in K_range:
    km = KMeans(n_clusters=k, random_state=42, n_init=10)
    km.fit(X_scaled)
    inertias.append(km.inertia_)
    sil_scores.append(silhouette_score(X_scaled, km.labels_))
    print(f"  k={k}: Inertia={km.inertia_:.1f}, Silhouette={sil_scores[-1]:.4f}")

best_k = list(K_range)[np.argmax(sil_scores)]
model = KMeans(n_clusters=best_k, random_state=42, n_init=10)
labels = model.fit_predict(X_scaled)

fig, axes = plt.subplots(1, 3, figsize=(18, 5))

axes[0].plot(K_range, inertias, "b-o")
axes[0].set_xlabel("k")
axes[0].set_ylabel("Inertia")
axes[0].set_title("Elbow Method")

axes[1].plot(K_range, sil_scores, "g-o")
axes[1].set_xlabel("k")
axes[1].set_ylabel("Silhouette Score")
axes[1].set_title("Silhouette Analysis")

scatter = axes[2].scatter(X[:, 0], X[:, 1], c=labels, cmap="viridis", s=30, alpha=0.7)
centers = scaler.inverse_transform(model.cluster_centers_)
axes[2].scatter(centers[:, 0], centers[:, 1], c="red", s=200, marker="X", label="Centroids")
axes[2].set_xlabel("Annual Income (k$)")
axes[2].set_ylabel("Spending Score (1-100)")
axes[2].set_title(f"K-Means (k={best_k})")
axes[2].legend()

plt.tight_layout()
plt.savefig("08_Clustering/kmeans_plot.png", dpi=150)
plt.close()

print(f"\n--- Key Takeaways ---")
print(f"- Best k={best_k} based on silhouette score.")
print(f"- K-Means found {best_k} customer segments.")
