"""
Truncated SVD (LSA)
===================
Singular Value Decomposition that only computes the top k singular values.
Unlike PCA, works directly on sparse matrices without centering.

Use when:  Sparse data (e.g., TF-IDF); NLP applications (LSA).
Pros:      Works on sparse matrices; fast; no centering needed.
Cons:      Components are harder to interpret; linear only.
"""

import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from sklearn.datasets import load_digits
from sklearn.decomposition import TruncatedSVD, PCA
from sklearn.preprocessing import StandardScaler
from scipy.sparse import csr_matrix

data = load_digits()
X, y = data.data, data.target
X_sparse = csr_matrix(X)

print("=" * 60)
print("TRUNCATED SVD")
print("=" * 60)

svd = TruncatedSVD(n_components=2, random_state=42)
X_svd = svd.fit_transform(X_sparse)

pca = PCA(n_components=2, random_state=42)
X_pca = pca.fit_transform(StandardScaler().fit_transform(X))

print(f"SVD variance explained: {svd.explained_variance_ratio_.sum()*100:.1f}%")
print(f"PCA variance explained: {pca.explained_variance_ratio_.sum()*100:.1f}%")

# Scree plot
svd_full = TruncatedSVD(n_components=20, random_state=42).fit(X_sparse)
cumvar = np.cumsum(svd_full.explained_variance_ratio_)

fig, axes = plt.subplots(1, 2, figsize=(14, 5))

axes[0].plot(range(1, 21), cumvar, "b-o", markersize=4)
axes[0].set_xlabel("Number of Components")
axes[0].set_ylabel("Cumulative Variance")
axes[0].set_title("Truncated SVD — Explained Variance")

scatter = axes[1].scatter(X_svd[:, 0], X_svd[:, 1], c=y, cmap="tab10", s=10, alpha=0.7)
plt.colorbar(scatter, ax=axes[1])
axes[1].set_xlabel("SVD Component 1")
axes[1].set_ylabel("SVD Component 2")
axes[1].set_title("Truncated SVD — 2D Projection")

plt.tight_layout()
plt.savefig("09_Dimensionality_Reduction/truncated_svd_plot.png", dpi=150)
plt.close()

print(f"\n--- Key Takeaways ---")
print(f"- Truncated SVD works directly on sparse matrices (no centering needed).")
print(f"- Key application: Latent Semantic Analysis (LSA) in NLP.")
