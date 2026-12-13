
import pandas as pd

df = pd.read_csv("StudentsPerformance.csv")

print("Shape:", df.shape)

print("\nTop Rows:")
print(df.head())

print("\nRandom Rows:")
print(df.sample(5))

print("\nNumber of Columns:", len(df.columns))
print("Column Names:", df.columns)
