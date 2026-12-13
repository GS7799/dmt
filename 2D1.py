#Q2. Implement K-Means clustering from scratch (without using sklearn). Apply it on a dataset of 2D points.

import numpy as np

X = np.array([
    [1, 2],
    [2, 3],
    [3, 4],
    [8, 8],
    [9, 9],
    [10, 10]
])

K = 2

centroids = X[[0, 3]].astype(float)

for i in range(10):

    distances = np.sqrt(((X[:, None] - centroids) ** 2).sum(axis=2))

    labels = np.argmin(distances, axis=1)

    new_centroids = np.array([
        X[labels == k].mean(axis=0) for k in range(K)
    ])

    if np.allclose(centroids, new_centroids):
        break

    centroids = new_centroids

print("Cluster Centers:")
print(centroids)

print("Cluster Labels:")
print(labels)
