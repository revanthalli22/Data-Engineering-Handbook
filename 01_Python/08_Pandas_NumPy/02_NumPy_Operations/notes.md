# NumPy Operations

## 1. Arithmetic operations

NumPy supports arithmetic operations directly on arrays.

```python
import numpy as np

a = np.array([10, 20, 30])
b = np.array([1, 2, 3])

print(a + b)
print(a - b)
print(a * b)
print(a / b)
```

Output:
```text
[11 22 33]
[ 9 18 27]
[10 40 90]
[10. 10. 10.]
```

These operations are element-wise.

## 2. Scalar operations

```python
a = np.array([10, 20, 30])

print(a + 5)
print(a * 2)
```

Output:
```text
[15 25 35]
[20 40 60]
```

## 3. Comparison operations

```python
a = np.array([10, 20, 30])

print(a > 15)
```

Output:
```text
[False  True  True]
```

Comparisons return Boolean arrays.

## 4. Boolean filtering

```python
sales = np.array([1000, 2500, 1500, 3000])

print(sales[sales > 2000])
```

Output:
```text
[2500 3000]
```

## 5. Aggregate functions

| Function | Purpose |
|---|---|
| `sum()` | Total |
| `mean()` | Average |
| `min()` | Minimum |
| `max()` | Maximum |
| `std()` | Standard deviation |
| `median()` | Median |
| `argmax()` | Index of maximum |
| `argmin()` | Index of minimum |

## 6. Axis parameter

For a 2D array, `axis` determines the direction of an operation.

```python
a = np.array([[10, 20], [30, 40]])

print(a.sum(axis=0))
print(a.sum(axis=1))
```

Output:
```text
[40 60]
[30 70]
```

- `axis=0`: aggregate down rows, producing one result per column.
- `axis=1`: aggregate across columns, producing one result per row.

## 7. Sorting

```python
a = np.array([40, 10, 30, 20])

print(np.sort(a))
```

Output:
```text
[10 20 30 40]
```

`np.sort()` returns a sorted copy.

## 8. Concatenation

```python
a = np.array([1, 2])
b = np.array([3, 4])

print(np.concatenate((a, b)))
```

Output:
```text
[1 2 3 4]
```

## 9. Stacking

```python
a = np.array([1, 2])
b = np.array([3, 4])

print(np.vstack((a, b)))
print(np.hstack((a, b)))
```

`vstack()` stacks vertically. `hstack()` stacks horizontally.

## 10. Broadcasting

Broadcasting allows NumPy to perform operations between compatible array shapes.

```python
a = np.array([10, 20, 30])

print(a + 5)
```

Output:
```text
[15 25 35]
```

The scalar is applied to every element.

## 11. Random values

```python
rng = np.random.default_rng(42)

print(rng.integers(1, 10, size=5))
```

A seeded random generator produces reproducible results for the same environment and generator usage.

## 12. Missing numeric values

NumPy uses `np.nan` to represent missing floating-point values.

```python
a = np.array([10.0, np.nan, 30.0])

print(np.isnan(a))
print(np.nanmean(a))
```

Output:
```text
[False  True False]
20.0
```

## 13. Data Engineering applications

- Calculate total transaction values.
- Identify unusually high amounts.
- Aggregate numerical batches.
- Filter numeric measurements.
- Generate test data.
- Perform efficient numerical transformations.

## 14. Interview questions

1. What is vectorized arithmetic? Applying operations to arrays without explicit Python loops.
2. What is broadcasting? Performing operations on compatible shapes.
3. What is Boolean indexing? Selecting elements using Boolean conditions.
4. What does `axis=0` mean? Aggregate down rows, giving column results.
5. What does `axis=1` mean? Aggregate across columns, giving row results.
6. What is `argmax()`? Returns the index of the maximum element.
7. What is concatenation? Joining arrays along an existing axis.
8. What is the difference between `sort()` and `np.sort()`? The array method can sort in place; `np.sort()` returns a sorted copy.
9. What does `np.nanmean()` do? Calculates the mean while ignoring NaN values.
10. What is a broadcasting error? An operation between shapes that are not compatible.
