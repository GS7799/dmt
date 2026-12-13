#Q1. Write a Python program to:
#a) Group by department and calculate average salary.
#b) Filter employees with salary more than 55000.
import pandas as pd

data = {
    'name': ['Alice', 'Bob', 'Charlie', 'David', 'Eve'],
    'department': ['HR', 'IT', 'HR', 'Finance', 'IT'],
    'salary': [50000, 60000, 55000, 65000, 62000]
}

df = pd.DataFrame(data)

print("Average Salary:")
print(df.groupby('department')['salary'].mean())

print("\nEmployees with salary more than 55000:")
print(df[df['salary'] > 55000])
