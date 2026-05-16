"""
Principal Component Analysis (PCA)
===================================
Linear dimensionality reduction that projects data onto orthogonal
axes (principal components) capturing maximum variance.

Use when:  Feature reduction; visualization; decorrelation.
Pros:      Fast; preserves global structure; decorrelates features.
Cons:      Linear only; loses interpretability of original features.
"""

import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from sklearn.datasets import load_digits
from sklearn.decomposition import PCA
from sklearn.preprocessing import StandardScaler

data = load_digits()
X, y = data.data, data.target

print("=" * 60)
print("PRINCIPAL COMPONENT ANALYSIS (PCA)")
print("=" * 60)

scaler = StandardScaler()
X_scaled = scaler.fit_transform(X)

# Full PCA to analyze variance
pca_full = PCA().fit(X_scaled)
cumvar = np.cumsum(pca_full.explained_variance_ratio_)

# How many components for 95% variance?
n_95 = np.argmax(cumvar >= 0.95) + 1
print(f"\nComponents for 95% variance: {n_95} (out of {X.shape[1]})")

# 2D projection
pca_2d = PCA(n_components=2).fit(X_scaled)
X_2d = pca_2d.transform(X_scaled)

print(f"Variance explained by 2 components: {pca_2d.explained_variance_ratio_.sum()*100:.1f}%")

fig, axes = plt.subplots(1, 2, figsize=(14, 5))

# Cumulative variance
axes[0].plot(range(1, len(cumvar)+1), cumvar, "b-")
axes[0].axhline(0.95, color="red", linestyle="--", label="95% threshold")
axes[0].axvline(n_95, color="green", linestyle="--", label=f"n={n_95}")
axes[0].set_xlabel("Number of Components")
axes[0].set_ylabel("Cumulative Variance Explained")
axes[0].set_title("PCA — Explained Variance")
axes[0].legend()

# 2D scatter
scatter = axes[1].scatter(X_2d[:, 0], X_2d[:, 1], c=y, cmap="tab10", s=10, alpha=0.7)
plt.colorbar(scatter, ax=axes[1])
axes[1].set_xlabel("PC1")
axes[1].set_ylabel("PC2")
axes[1].set_title("PCA — 2D Projection of Digits")

plt.tight_layout()
plt.savefig("09_Dimensionality_Reduction/pca_plot.png", dpi=150)
plt.close()

print(f"\n--- Key Takeaways ---")
print(f"- PCA reduced {X.shape[1]} features to {n_95} while keeping 95% of info.")
print(f"- Even 2 components show clear digit clustering.")
