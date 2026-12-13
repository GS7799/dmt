import numpy as np

# Q1. Write a NumPy program to get the numpy version and show numpy build Configuration.
print("Q1. NumPy Version:", np.__version__)
np.show_config()

# Q2. Write a NumPy program to get help on the add function.
print("\nQ2. Help on add function:")
help(np.add)

# Q3. Write a NumPy program to test whether none of the elements of a given array is zero.
a = np.array([1, 2, 3, 4, 5])
print("\nQ3.", np.all(a != 0))

# Q4. Write a NumPy program to test a given array element-wise for finiteness (not infinity or not a Number). Sample data: [1, 0, np.nan, np.inf]
a = np.array([1, 0, np.nan, np.inf])
print("\nQ4.", np.isfinite(a))

# Q5. Write a NumPy program to create an element-wise comparison (greater, greater_equal, less and less_equal) of two given arrays.
a = np.array([10, 20, 30])
b = np.array([15, 20, 25])

print("\nQ5. Greater:", np.greater(a, b))
print("Greater Equal:", np.greater_equal(a, b))
print("Less:", np.less(a, b))
print("Less Equal:", np.less_equal(a, b))

# Q6. Write a NumPy program to create an array with the values 1, 7, 13, 105 and determine the size of the memory occupied by the array.
a = np.array([1, 7, 13, 105])
print("\nQ6. Array:", a)
print("Memory:", a.itemsize * a.size, "bytes")

# Q7. Write a NumPy program to create an array of all the even integers from 30 to 70.
a = np.arange(30, 71, 2)
print("\nQ7. Even Numbers:", a)
