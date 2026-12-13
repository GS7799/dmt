#Q2. Given a set of 2D points:
#(1,2), (2,3), (3,4), (8,8), (9,9), (10,10)
#Apply K-Means clustering with k=2 to divide the points into two groups. Display the cluster centers and the group assignment of each point.

import numpy as np
from sklearn.cluster import KMeans

X = np.array([
    [1, 2],
    [2, 3],
    [3, 4],
    [8, 8],
    [9, 9],
    [10, 10]
])

kmeans = KMeans(n_clusters=2, random_state=0, n_init=10)
kmeans.fit(X)

print("Cluster Centers:")
print(kmeans.cluster_centers_)

print("\nLabels:")
print(kmeans.labels_)
