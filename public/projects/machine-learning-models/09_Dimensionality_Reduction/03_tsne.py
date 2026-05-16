"""
t-SNE (t-Distributed Stochastic Neighbor Embedding)
=====================================================
Nonlinear dimensionality reduction that preserves local structure.
Maps high-dimensional data to 2D/3D for visualization.

Use when:  Visualizing high-dimensional data; exploring cluster structure.
Pros:      Excellent for visualization; preserves local neighborhoods.
Cons:      Non-deterministic; slow; can't be used for new data; not for general DR.
"""

import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from sklearn.datasets import load_digits
from sklearn.manifold import TSNE
from sklearn.decomposition import PCA
from sklearn.preprocessing import StandardScaler

data = load_digits()
X, y = data.data, data.target

print("=" * 60)
print("t-SNE VISUALIZATION")
print("=" * 60)

X_scaled = StandardScaler().fit_transform(X)

# PCA first for comparison
pca_2d = PCA(n_components=2).fit_transform(X_scaled)

# t-SNE with different perplexities
perplexities = [5, 30, 50]
tsne_results = {}
for p in perplexities:
    tsne = TSNE(n_components=2, perplexity=p, random_state=42, n_iter=1000)
    result = tsne.fit_transform(X_scaled)
    tsne_results[p] = result
    print(f"  perplexity={p}: Done")

fig, axes = plt.subplots(1, 3, figsize=(18, 5))

for ax, (p, result) in zip(axes, tsne_results.items()):
    scatter = ax.scatter(result[:, 0], result[:, 1], c=y, cmap="tab10", s=5, alpha=0.7)
    ax.set_title(f"t-SNE (perplexity={p})")
    ax.set_xticks([])
    ax.set_yticks([])

plt.tight_layout()
plt.savefig("09_Dimensionality_Reduction/tsne_plot.png", dpi=150)
plt.close()

print(f"\n--- Key Takeaways ---")
print(f"- t-SNE creates stunning 2D visualizations of high-dimensional data.")
print(f"- Perplexity controls local vs global structure emphasis.")
print(f"- Used only for visualization, NOT for general dimensionality reduction.")
