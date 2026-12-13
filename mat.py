import numpy as np
import pandas as pd

# Q1. Write a NumPy program to create a 3x3 identity matrix.
a = np.identity(3)
print("Q1. Identity Matrix:\n", a)

# Q2. Write a NumPy program to generate a random number between 0 and 1.
print("\nQ2. Random Number:", np.random.rand())

# Q3. Write a NumPy program to generate an array of 15 random numbers from a standard normal distribution.
print("\nQ3. Random Numbers:", np.random.randn(15))

# Q4. Write a NumPy program to create a vector with values ranging from 15 to 55 and print all values except the first and last.
a = np.arange(15, 56)
print("\nQ4.", a[1:-1])

# Q5. Write a NumPy program to create a 3X4 array using and iterate over it.
a = np.arange(12).reshape(3, 4)
print("\nQ5. Array:\n", a)

for row in a:
    for x in row:
        print(x, end=" ")
    print()

# Q6. Write a NumPy program to create a vector of length 5 filled with arbitrary integers from 0 to 10.
a = np.random.randint(0, 11, 5)
print("\nQ6. Random Integers:", a)

# Q7. Write a Pandas program to convert a NumPy array to a Pandas series. Sample NumPy array: d1 = [10, 20, 30, 40, 50].
d1 = np.array([10, 20, 30, 40, 50])
s = pd.Series(d1)
print("\nQ7. Pandas Series:\n", s)
