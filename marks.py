#Q2. Create a dataset of students with Marks in Maths and Science. Use K-Means clustering (k=3) to group students into performance levels. Print the cluster centers.

import pandas as pd
from sklearn.cluster import KMeans

data = {
    'Maths': [30, 35, 40, 60, 65, 70, 85, 90, 95],
    'Science': [35, 40, 45, 60, 65, 70, 85, 90, 95]
}

df = pd.DataFrame(data)

kmeans = KMeans(n_clusters=3, random_state=0, n_init=10)
kmeans.fit(df)

print("Cluster Centers:")
print(kmeans.cluster_centers_)
