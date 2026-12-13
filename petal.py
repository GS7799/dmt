#Q1. Apply K-Means clustering on the Iris dataset (from sklearn).Use features: SepalLength, SepalWidth, PetalLength, PetalWidth. Cluster into 3 groups. Compare cluster labels with actual species

from sklearn.datasets import load_iris
from sklearn.cluster import KMeans
import pandas as pd

iris = load_iris()

X = iris.data

kmeans = KMeans(n_clusters=3, random_state=0, n_init=10)
kmeans.fit(X)

print("Cluster Labels:")
print(kmeans.labels_)

df = pd.DataFrame(X, columns=iris.feature_names)
df['Actual Species'] = iris.target
df['Cluster'] = kmeans.labels_

print("\nComparison:")
print(df)
