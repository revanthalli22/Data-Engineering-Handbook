# NumPy Basics – Python Examples

import numpy as np

# 01. Create an array
a = np.array([10, 20, 30])
print("01.", a)

# 02. Create a 2D array
b = np.array([[1, 2], [3, 4]])
print("\n02.\n", b)

# 03. Zeros
print("\n03.", np.zeros(5))

# 04. Ones
print("\n04.", np.ones(4))

# 05. Arange
print("\n05.", np.arange(1, 10, 2))

# 06. Linspace
print("\n06.", np.linspace(0, 10, 5))

# 07. Full
print("\n07.", np.full(4, 7))

# 08. Identity matrix
print("\n08.\n", np.eye(3))

# 09. Dimensions
print("\n09. Dimensions:", b.ndim)

# 10. Shape
print("\n10. Shape:", b.shape)

# 11. Size
print("\n11. Elements:", b.size)

# 12. Data type
print("\n12. Data type:", b.dtype)

# 13. Explicit float type
c = np.array([1, 2, 3], dtype=float)
print("\n13.", c)

# 14. Indexing
print("\n14.", a[0])

# 15. Negative indexing
print("\n15.", a[-1])

# 16. Slicing
d = np.array([10, 20, 30, 40, 50])
print("\n16.", d[1:4])

# 17. 2D indexing
print("\n17.", b[1, 0])

# 18. 2D row selection
print("\n18.", b[0])

# 19. Reshape
e = np.arange(1, 7).reshape(2, 3)
print("\n19.\n", e)

# 20. Flatten
print("\n20.", e.flatten())

# 21. Ravel
print("\n21.", e.ravel())

# 22. Convert list to array
python_list = [100, 200, 300]
array = np.array(python_list)
print("\n22.", array)

# 23. Convert array to list
print("\n23.", array.tolist())

# 24. Create boolean array
f = np.array([True, False, True])
print("\n24.", f)

# 25. Customer sales amounts
sales = np.array([1000, 1500, 2000, 2500])
print("\n25. Total sales:", sales.sum())

# 26. Number of orders
order_counts = np.array([10, 20, 15, 25])
print("\n26. Total orders:", order_counts.sum())

# 27. Average sales
print("\n27. Average:", sales.mean())

# 28. Maximum sales
print("\n28. Maximum:", sales.max())

# 29. Minimum sales
print("\n29. Minimum:", sales.min())

# 30. Unique values
statuses = np.array([1, 1, 2, 2, 3])
print("\n30. Unique:", np.unique(statuses))
