# NumPy Operations – Practice Solutions

## Q1. Add two arrays.

```python
import numpy as np
a = np.array([10, 20, 30])
b = np.array([1, 2, 3])
print(a + b)
```
Output:
```text
[11 22 33]
```

## Q2. Multiply every element by 5.

```python
print(np.array([1, 2, 3]) * 5)
```
Output:
```text
[ 5 10 15]
```

## Q3. Find sales greater than 2000.

```python
sales = np.array([1000, 2500, 1500, 3000])
print(sales[sales > 2000])
```
Output:
```text
[2500 3000]
```

## Q4. Calculate total sales.

```python
print(np.array([100, 200, 300]).sum())
```
Output:
```text
600
```

## Q5. Calculate the average.

```python
print(np.array([10, 20, 30]).mean())
```
Output:
```text
20.0
```

## Q6. Find the maximum value's index.

```python
a = np.array([10, 50, 20])
print(np.argmax(a))
```
Output:
```text
1
```

## Q7. Sort an array.

```python
print(np.sort([40, 10, 30, 20]))
```
Output:
```text
[10 20 30 40]
```

## Q8. Concatenate two arrays.

```python
print(np.concatenate(([1, 2], [3, 4])))
```
Output:
```text
[1 2 3 4]
```

## Q9. Find column totals.

```python
a = np.array([[10, 20], [30, 40]])
print(a.sum(axis=0))
```
Output:
```text
[40 60]
```

## Q10. Find row totals.

```python
print(a.sum(axis=1))
```
Output:
```text
[30 70]
```

## Q11. Replace values above 100 with HIGH.

```python
a = np.array([50, 150, 200])
print(np.where(a > 100, "HIGH", "LOW"))
```
Output:
```text
['LOW' 'HIGH' 'HIGH']
```

## Q12. Find unique values.

```python
print(np.unique([1, 1, 2, 3, 3]))
```
Output:
```text
[1 2 3]
```

## Q13. Calculate the mean while ignoring NaN.

```python
a = np.array([10.0, np.nan, 30.0])
print(np.nanmean(a))
```
Output:
```text
20.0
```

## Q14. Count occurrences of each value.

```python
values, counts = np.unique(
    [1, 1, 2, 3, 3],
    return_counts=True
)

print(values)
print(counts)
```
Output:
```text
[1 2 3]
[2 1 2]
```

## Q15. Explain broadcasting.

**Answer:** Broadcasting allows compatible arrays of different shapes to participate in element-wise operations.

Example:

```python
print(np.array([10, 20, 30]) + 5)
```
Output:
```text
[15 25 35]
```

## Q16. Find the standard deviation.

```python
print(np.std([10, 20, 30]))
```
Output:
```text
8.16496580927726
```

## Q17. Stack arrays vertically.

```python
print(np.vstack(([1, 2], [3, 4])))
```
Output:
```text
[[1 2]
 [3 4]]
```

## Q18. Stack arrays horizontally.

```python
print(np.hstack(([1, 2], [3, 4])))
```
Output:
```text
[1 2 3 4]
```

## Q19. Find the minimum value.

```python
print(np.min([10, 5, 20]))
```
Output:
```text
5
```

## Q20. Filter sales between 1000 and 3000, inclusive.

```python
sales = np.array([500, 1000, 2000, 3000, 4000])
print(sales[(sales >= 1000) & (sales <= 3000)])
```
Output:
```text
[1000 2000 3000]
