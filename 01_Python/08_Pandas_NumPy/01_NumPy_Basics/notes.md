# NumPy Basics

## 1. What is NumPy?

NumPy stands for Numerical Python. It is a Python library used for numerical computing and working with arrays.

It provides:
- Efficient multidimensional arrays.
- Mathematical operations.
- Statistical calculations.
- Array indexing and slicing.
- Vectorized operations.

Install:

```powershell
python -m pip install numpy
```

Import:

```python
import numpy as np
```

`np` is the commonly used alias for NumPy.

## 2. What is an array?

An array stores multiple values in an organized structure.

Python list:

```python
numbers = [10, 20, 30]
```

NumPy array:

```python
import numpy as np

numbers = np.array([10, 20, 30])
print(numbers)
```

Output:
```text
[10 20 30]
```

## 3. Create NumPy arrays

```python
np.array([10, 20, 30])
np.array([[1, 2], [3, 4]])
np.zeros(5)
np.ones(4)
np.arange(1, 10)
np.linspace(0, 10, 5)
np.full(4, 7)
np.eye(3)
```

Key differences:
- `zeros()` creates an array of zeros.
- `ones()` creates an array of ones.
- `arange()` creates values using a step interval.
- `linspace()` creates a specified number of evenly spaced values.
- `full()` fills an array with a chosen value.
- `eye()` creates an identity matrix.

## 4. Dimensions of an array

```python
a = np.array([10, 20, 30])
b = np.array([[1, 2], [3, 4]])
```

- 1D array: one sequence of values.
- 2D array: rows and columns.
- 3D array: collection of 2D arrays.

## 5. Important array attributes

```python
a = np.array([[1, 2, 3], [4, 5, 6]])

print(a.ndim)
print(a.shape)
print(a.size)
print(a.dtype)
```

Output:
```text
2
(2, 3)
6
int64
```

The exact integer dtype can vary by platform.

| Attribute | Meaning |
|---|---|
| `ndim` | Number of dimensions |
| `shape` | Size along each dimension |
| `size` | Total number of elements |
| `dtype` | Data type of elements |

## 6. Data types

NumPy arrays generally store elements using a common data type.

```python
a = np.array([1, 2, 3], dtype=float)
print(a)
```

Output:
```text
[1. 2. 3.]
```

Common types include:
- `int32`, `int64`
- `float32`, `float64`
- `bool`
- String types

## 7. Indexing

```python
a = np.array([10, 20, 30, 40])

print(a[0])
print(a[-1])
```

Output:
```text
10
40
```

NumPy indexing starts at zero.

For a 2D array:

```python
a = np.array([[10, 20], [30, 40]])

print(a[0, 1])
```

Output:
```text
20
```

## 8. Slicing

```python
a = np.array([10, 20, 30, 40, 50])

print(a[1:4])
print(a[:3])
print(a[2:])
```

Output:
```text
[20 30 40]
[10 20 30]
[30 40 50]
```

## 9. Reshape

Reshape changes the dimensions of an array without changing its elements.

```python
a = np.arange(1, 7)

b = a.reshape(2, 3)

print(b)
```

Output:
```text
[[1 2 3]
 [4 5 6]]
```

The requested shape must contain the same number of elements.

## 10. Flatten and ravel

Both can convert a multidimensional array into one dimension.

```python
a = np.array([[1, 2], [3, 4]])

print(a.flatten())
print(a.ravel())
```

`flatten()` returns a copy. `ravel()` returns a flattened view where possible.

## 11. NumPy arrays versus Python lists

| Feature | Python list | NumPy array |
|---|---|---|
| Data types | Can mix types | Usually one common dtype |
| Mathematical operations | Often require loops | Vectorized operations |
| Numerical workloads | Less specialized | Efficient |
| Multidimensional data | Nested lists | Native multidimensional arrays |

## 12. Data Engineering applications

NumPy is useful for:
- Numerical calculations.
- Statistical summaries.
- Working with numeric datasets.
- Preparing data for analytical processing.
- Efficient calculations on arrays.

For structured tabular data, Pandas is often more convenient.

## 13. Interview questions

1. What is NumPy? A numerical computing library for Python.
2. What is an ndarray? NumPy's multidimensional array object.
3. What is `ndim`? Number of array dimensions.
4. What is `shape`? Dimensions and sizes of the array.
5. What is `dtype`? Data type of array elements.
6. What does `arange()` do? Creates values using a step interval.
7. What does `linspace()` do? Creates a specified number of evenly spaced values.
8. What does `reshape()` do? Changes array shape while preserving element count.
9. What is vectorization? Applying operations to arrays without explicitly writing Python loops.
10. What is the difference between `flatten()` and `ravel()`? `flatten()` copies; `ravel()` returns a view when possible.
