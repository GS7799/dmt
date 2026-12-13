#Q1. Read the dataset (income.csv) with Age and Annual Income. Apply K-Means clustering with 2 clusters and print the cluster labels for each data point.

import pandas as pd
from sklearn.cluster import KMeans

df = pd.read_csv("income.csv")

X = df[['Age', 'Annual Income']]

kmeans = KMeans(n_clusters=2, random_state=0, n_init=10)
kmeans.fit(X)

print("Cluster Labels:")
print(kmeans.labels_)
