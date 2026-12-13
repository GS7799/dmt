#Q1. Read the dataset (employee.csv) containing employee names and their salaries. Apply K-Means clustering with k=2 to group employees into Low Salary and High Salary categories. Display the cluster centers and the group assignment of each employee.

import pandas as pd
from sklearn.cluster import KMeans

df = pd.read_csv("employee.csv")

X = df[['Salary']]

kmeans = KMeans(n_clusters=2, random_state=0, n_init=10)
kmeans.fit(X)

print("Cluster Centers:")
print(kmeans.cluster_centers_)

df['Cluster'] = kmeans.labels_

print("\nEmployee Groups:")
print(df)
