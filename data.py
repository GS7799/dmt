import pandas as pd

data = {
    'name': ['Amit', 'Rahul', 'Sneha', 'Priya', 'Raj',
             'Amit', 'Kiran', None, 'Neha', 'John'],
    'salary': [30000, 40000, 35000, None, 50000,
               30000, 45000, 38000, 42000, 55000],
    'department': ['HR', 'IT', 'Sales', 'HR', 'IT',
                   'HR', 'Sales', '', 'IT', 'Finance']
}

df = pd.DataFrame(data)

print("Original Data:")
print(df)

df = df.drop_duplicates()
df = df.replace('', pd.NA)
df = df.dropna()

print("\nModified Data:")
print(df)
