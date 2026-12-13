#Q3. Write a Python program to:
#a) Remove duplicate rows from the dataset.
#b) Replace 'Stationery' with 'Office Supplies' in the Category column.
#c) Display the count of products in each category after replacement.

import pandas as pd

data = {
    "Product": ["Pen", "Notebook", "Chair", "Table", "Mouse", "Laptop", "Pen", "Table"],
    "Price": [10, 50, 1000, 1500, 700, 55000, 10, 1500],
    "Quantity": [100, 200, 5, 2, 10, 1, 100, 2],
    "Category": ["Stationery", "Stationery", "Furniture", "Furniture", "Electronics", "Electronics", "Stationery", "Furniture"]
}

df = pd.DataFrame(data)

df = df.drop_duplicates()

df['Category'] = df['Category'].replace('Stationery', 'Office Supplies')

print("Modified Data:")
print(df)

print("\nCategory Count:")
print(df['Category'].value_counts())
