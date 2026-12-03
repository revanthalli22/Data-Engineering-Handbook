# NumPy Basics – Practice Solutions

## Q1. Create an array containing 10, 20, 30.

```python
import numpy as np
a = np.array([10, 20, 30])
print(a)
```
Output:
```text
[10 20 30]
```

## Q2. Create a 2D array with two rows and two columns.

```python
a = np.array([[1, 2], [3, 4]])
print(a)
```
Output:
```text
[[1 2]
 [3 4]]
```

## Q3. Create an array of five zeros.

```python
print(np.zeros(5))
```
Output:
```text
[0. 0. 0. 0. 0.]
```

## Q4. Generate numbers from 1 to 10, excluding 10.

```python
print(np.arange(1, 10))
```
Output:
```text
[1 2 3 4 5 6 7 8 9]
```

## Q5. Generate five evenly spaced values from 0 to 20.

```python
print(np.linspace(0, 20, 5))
```
Output:
```text
[ 0.  5. 10. 15. 20.]
```

## Q6. Find the dimensions of an array.

```python
a = np.array([[1, 2], [3, 4]])
print(a.ndim)
```
Output:
```text
2
```

## Q7. Find the shape of an array.

```python
a = np.array([[1, 2, 3], [4, 5, 6]])
print(a.shape)
```
Output:
```text
(2, 3)
```

## Q8. Find the total number of elements.

```python
print(a.size)
```
Output:
```text
6
```

## Q9. Access the second element.

```python
a = np.array([10, 20, 30])
print(a[1])
```
Output:
```text
20
```

## Q10. Extract the middle three elements.

```python
a = np.array([10, 20, 30, 40, 50])
print(a[1:4])
```
Output:
```text
[20 30 40]
```

## Q11. Access the value 40 in a 2D array.

```python
a = np.array([[10, 20], [30, 40]])
print(a[1, 1])
```
Output:
```text
40
```

## Q12. Reshape six values into two rows and three columns.

```python
a = np.arange(1, 7).reshape(2, 3)
print(a)
```
Output:
```text
[[1 2 3]
 [4 5 6]]
```

## Q13. Convert a NumPy array into a Python list.

```python
a = np.array([1, 2, 3])
print(a.tolist())
```
Output:
```text
[1, 2, 3]
```

## Q14. Find the average of sales.

```python
sales = np.array([100, 200, 300])
print(sales.mean())
```
Output:
```text
200.0
```

## Q15. Find unique values.

```python
a = np.array([1, 1, 2, 2, 3])
print(np.unique(a))
```
Output:
```text
[1 2 3]
```

## Q16. Explain `flatten()` versus `ravel()`.

**Answer:** `flatten()` returns a copy. `ravel()` returns a view when possible.

## Q17. Find the maximum order count.

```python
orders = np.array([10, 25, 15, 40])
print(orders.max())
```
Output:
```text
40
```

## Q18. Create a 3x3 array of ones.

```python
print(np.ones((3, 3)))
```
Output:
```text
[[1. 1. 1.]
 [1. 1. 1.]
 [1. 1. 1.]]
```

## Q19. Create an array filled with 100.

```python
print(np.full(4, 100))
```
Output:
```text
[100 100 100 100]
```

## Q20. Calculate total sales from an array.

```python
sales = np.array([1000, 2000, 3000])
print(sales.sum())
```
Output:
```text
6000
