#Q3. Use the dataset (products.csv) with columns Price and Sales. Cluster products into 3 groups (Low, Medium, High selling products). Print cluster centers and plot the result.

import pandas as pd
import matplotlib.pyplot as plt
from sklearn.cluster import KMeans

df = pd.read_csv("products.csv")

X = df[['Price', 'Sales']]

kmeans = KMeans(n_clusters=3, random_state=0, n_init=10)
kmeans.fit(X)

print("Cluster Centers:")
print(kmeans.cluster_centers_)

plt.scatter(df['Price'], df['Sales'], c=kmeans.labels_)

plt.scatter(kmeans.cluster_centers_[:, 0],
            kmeans.cluster_centers_[:, 1],
            marker='X', s=200)

plt.xlabel("Price")
plt.ylabel("Sales")
plt.title("Product Clustering")
plt.show()
