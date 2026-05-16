"""
Kernel PCA
==========
Nonlinear extension of PCA using the kernel trick. Can capture
complex nonlinear structures in the data.

Use when:  Nonlinear structure; PCA fails to separate classes.
Pros:      Captures nonlinear patterns; kernel flexibility.
Cons:      Slower; harder to tune; kernel choice matters.
"""

import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from sklearn.datasets import make_circles
from sklearn.decomposition import PCA, KernelPCA

X, y = make_circles(n_samples=500, noise=0.05, factor=0.3, random_state=42)

print("=" * 60)
print("KERNEL PCA")
print("=" * 60)

pca = PCA(n_components=2).fit_transform(X)
kpca_rbf = KernelPCA(n_components=2, kernel="rbf", gamma=15).fit_transform(X)
kpca_poly = KernelPCA(n_components=2, kernel="poly", degree=4).fit_transform(X)

fig, axes = plt.subplots(1, 3, figsize=(18, 5))

axes[0].scatter(pca[:, 0], pca[:, 1], c=y, cmap="viridis", s=20)
axes[0].set_title("Standard PCA (linear — fails)")

axes[1].scatter(kpca_rbf[:, 0], kpca_rbf[:, 1], c=y, cmap="viridis", s=20)
axes[1].set_title("Kernel PCA (RBF — succeeds)")

axes[2].scatter(kpca_poly[:, 0], kpca_poly[:, 1], c=y, cmap="viridis", s=20)
axes[2].set_title("Kernel PCA (Polynomial)")

plt.tight_layout()
plt.savefig("09_Dimensionality_Reduction/kernel_pca_plot.png", dpi=150)
plt.close()

print(f"\n--- Key Takeaways ---")
print(f"- Standard PCA fails to separate concentric circles.")
print(f"- Kernel PCA (RBF) maps data to a space where classes are linearly separable.")
