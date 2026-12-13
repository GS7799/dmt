import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("iris1.csv")

df['species'].value_counts().plot(kind='bar')

plt.xlabel("Species")
plt.ylabel("Frequency")
plt.title("Iris Species Frequency")
plt.show()

for species in df['species'].unique():
    data = df[df['species'] == species]['sepal_length']
    plt.hist(data, alpha=0.5, label=species)

plt.xlabel("Sepal Length")
plt.ylabel("Frequency")
plt.title("Histogram of Iris Species")
plt.legend()
plt.show()
