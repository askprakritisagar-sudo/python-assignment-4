
# numpy_demo.py
# Demonstrating NumPy features and differences with Python lists

import numpy as np

# -------------------------------
# Part (a) Key Differences Example
# -------------------------------

# Python List
py_list = [1, 2, 3, 4, 5]
print("Python List:", py_list)

# NumPy Array
np_array = np.array([1, 2, 3, 4, 5])
print("NumPy Array:", np_array)

# Example of vectorized operation
print("\nAdding 10 to each element:")
print("List (manual loop):", [x + 10 for x in py_list])
print("NumPy Array (vectorized):", np_array + 10)

# -------------------------------
# Part (b) Creating Arrays
# -------------------------------

# One-dimensional array
arr1 = np.array([10, 20, 30, 40, 50])
print("\n1D Array:", arr1)
print("Shape:", arr1.shape)
print("Dimensions:", arr1.ndim)
print("Data Type:", arr1.dtype)

# Two-dimensional array
arr2 = np.array([[1, 2, 3], [4, 5, 6]])
print("\n2D Array:\n", arr2)
print("Shape:", arr2.shape)
print("Dimensions:", arr2.ndim)
print("Data Type:", arr2.dtype)

# -------------------------------
# Broadcasting Example
# -------------------------------
print("\nBroadcasting Example:")
print("Original 2D Array:\n", arr2)
print("Add scalar 5:\n", arr2 + 5)
print("Add 1D array [10,20,30]:\n", arr2 + np.array([10, 20, 30]))
