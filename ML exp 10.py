from sklearn.mixture import GaussianMixture
import numpy as np
X = np.array([
    [1.0, 2.0],
    [1.5, 1.8],
    [5.0, 8.0],
    [8.0, 8.0],
    [1.0, 0.6],
    [9.0, 11.0]
])
gmm = GaussianMixture(n_components=2, random_state=42)
gmm.fit(X)
labels = gmm.predict(X)
print("Data Points:")
print(X)
print("\nCluster Labels:")
print(labels)
print("\nMeans:")
print(gmm.means_)
print("\nCovariances:")
print(gmm.covariances_)
print("\nWeights:")
print(gmm.weights_)
