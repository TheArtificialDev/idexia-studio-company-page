# 🧠 Comprehensive Numerical Machine Learning Models

A complete reference library of **59 Python scripts** covering every major numerical ML algorithm — from simple linear regression to advanced boosting ensembles and clustering techniques.

## 📁 Project Structure

| # | Category | Models | Scripts |
|---|----------|--------|---------|
| 01 | **Linear Regression** | Simple, Multiple, Ridge, Lasso, Elastic Net, Bayesian Ridge, Huber | 7 |
| 02 | **Nonlinear Regression** | Polynomial, SVR, Decision Tree, KNN, Gaussian Process, MLP | 6 |
| 03 | **Classification (Linear)** | Logistic Regression, SVM, LDA, Ridge, SGD | 5 |
| 04 | **Classification (Nonlinear)** | KNN, Decision Tree, Gaussian NB, Multinomial NB, QDA, MLP, GP | 7 |
| 05 | **Ensemble — Bagging** | Random Forest, Bagging, Extra Trees (clf + reg) | 6 |
| 06 | **Ensemble — Boosting** | AdaBoost, Gradient Boosting, HistGB, XGBoost, LightGBM (clf + reg) | 10 |
| 07 | **Ensemble — Stacking/Voting** | Voting, Stacking (clf + reg) | 4 |
| 08 | **Clustering** | K-Means, Mini-Batch, DBSCAN, Agglomerative, Mean Shift, Spectral, Affinity Propagation, BIRCH, OPTICS, Gaussian Mixture | 10 |
| 09 | **Dimensionality Reduction** | PCA, Kernel PCA, t-SNE, Truncated SVD | 4 |

## 🚀 Quick Start

```bash
# 1. Install dependencies
pip install -r requirements.txt

# 2. Run any model script
python 01_Linear_Regression/01_simple_linear_regression.py
```

## 📊 Datasets Used

| Dataset | Source | Task |
|---------|--------|------|
| California Housing | `sklearn.datasets` | Regression |
| Diabetes | `sklearn.datasets` | Regression |
| Iris | `sklearn.datasets` | Classification + Clustering |
| Wine | `sklearn.datasets` | Classification |
| Breast Cancer | `sklearn.datasets` | Classification (binary) |
| Digits | `sklearn.datasets` | Classification (multi-class) |
| Mall Customers | CSV (datasets/) | Clustering |
| Synthetic Blobs | `sklearn.datasets.make_blobs` | Clustering |
| Synthetic Moons | `sklearn.datasets.make_moons` | Clustering |

## 📐 Script Structure

Every script follows a consistent, educational format:

1. **Docstring** — Algorithm description, use cases, pros/cons
2. **Data Loading** — Load and explore the dataset
3. **Preprocessing** — Scaling, encoding, train/test split
4. **Model Training** — Fit the model with sensible defaults
5. **Evaluation** — Task-appropriate metrics
6. **Visualization** — Matplotlib/Seaborn plots
7. **Key Takeaways** — Printed summary of results

## 🛠️ Requirements

- Python 3.9+
- See `requirements.txt` for all dependencies

## 📝 License

This project is for educational purposes.
