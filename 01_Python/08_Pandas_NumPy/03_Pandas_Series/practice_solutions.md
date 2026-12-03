# Pandas Series – Practice Solutions

## Q1. Create a Series with three values.

```python
import pandas as pd
s = pd.Series([10, 20, 30])
print(s)
```
Output:
```text
0    10
1    20
2    30
dtype: int64
```

## Q2. Create a Series with custom index labels.

```python
s = pd.Series([100, 200], index=["A", "B"])
print(s)
```
Output:
```text
A    100
B    200
dtype: int64
```

## Q3. Access the value with label B.

```python
print(s.loc["B"])
```
Output:
```text
200
```

## Q4. Access the first value by position.

```python
print(s.iloc[0])
```
Output:
```text
100
```

## Q5. Find the total of a Series.

```python
s = pd.Series([10, 20, 30])
print(s.sum())
```
Output:
```text
60
```

## Q6. Find the average.

```python
print(s.mean())
```
Output:
```text
20.0
```

## Q7. Filter values greater than 100.

```python
s = pd.Series([50, 150, 250])
print(s[s > 100])
```
Output:
```text
1    150
2    250
dtype: int64
```

## Q8. Find missing values.

```python
s = pd.Series([10, None, 30])
print(s.isna())
```
Output:
```text
0    False
1     True
2    False
dtype: bool
```

## Q9. Replace missing values with zero.

```python
print(s.fillna(0))
```
Output:
```text
0    10.0
1     0.0
2    30.0
dtype: float64
```

## Q10. Remove missing values.

```python
print(s.dropna())
```
Output:
```text
0    10.0
2    30.0
dtype: float64
```

## Q11. Convert strings to uppercase.

```python
names = pd.Series(["ravi", "priya"])
print(names.str.upper())
```
Output:
```text
0     RAVI
1    PRIYA
dtype: object
```

## Q12. Count each status.

```python
s = pd.Series(["SUCCESS", "FAILED", "SUCCESS"])
print(s.value_counts())
```
Output:
```text
SUCCESS    2
FAILED     1
Name: count, dtype: int64
```

## Q13. Find unique statuses.

```python
print(s.unique())
```
Output:
```text
['SUCCESS' 'FAILED']
```

## Q14. Multiply every value by 10.

```python
s = pd.Series([1, 2, 3])
print(s * 10)
```
Output:
```text
0    10
1    20
2    30
dtype: int64
```

## Q15. Sort values.

```python
s = pd.Series([30, 10, 20])
print(s.sort_values())
```
Output:
```text
1    10
2    20
0    30
dtype: int64
```

## Q16. Convert a Series into a dictionary.

```python
s = pd.Series([100, 200], index=["A", "B"])
print(s.to_dict())
```
Output:
```text
{'A': 100, 'B': 200}
```

## Q17. Find the number of characters in each name.

```python
names = pd.Series(["Ravi", "Priya"])
print(names.str.len())
```
Output:
```text
0    4
1    5
dtype: int64
```

## Q18. Classify amounts above 1000 as HIGH.

```python
s = pd.Series([500, 1500])
print(s.apply(lambda x: "HIGH" if x > 1000 else "LOW"))
```
Output:
```text
0     LOW
1    HIGH
dtype: object
```

## Q19. Explain `.loc` and `.iloc`.

**Answer:** `.loc` selects using index labels; `.iloc` selects using integer positions.

## Q20. Explain Series versus DataFrame.

**Answer:** Series is one-dimensional. DataFrame is a two-dimensional structure with rows and columns.
