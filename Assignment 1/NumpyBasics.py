import numpy as np

# Define a 1D array
my_array = np.array([1, 2, 3, 4], dtype=np.int64)

# Define a 2D array
my_2d_array = np.array([[1, 2, 3, 4],
                        [5, 6, 7, 8]],
                       dtype=np.int64)

# Define a 3D array
my_3d_array = np.array([[[1, 2, 3, 4],
                         [5, 6, 7, 8]],
                        [[1, 2, 3, 4],
                         [9, 10, 11, 12]]],
                       dtype=np.int64)

# Print arrays
print("Printing my_array:")
print(my_array)

print("\nPrinting my_2d_array:")
print(my_2d_array)

print("\nPrinting my_3d_array:")
print(my_3d_array)

# NumPy Functions
print("\n===== NumPy Functions on my_2d_array =====")

# 1. Mean
print("Mean:", np.mean(my_2d_array))

# 2. Maximum
print("Maximum:", np.max(my_2d_array))

# 3. Minimum
print("Minimum:", np.min(my_2d_array))

# 4. Sum
print("Sum:", np.sum(my_2d_array))

# 5. Standard Deviation
print("Standard Deviation:", np.std(my_2d_array))

# 6. Shape
print("Shape:", my_2d_array.shape)

# 7. Size
print("Size:", my_2d_array.size)

# 8. Number of Dimensions
print("Dimensions:", my_2d_array.ndim)



