# Pandas Series

## 1. What is Pandas?

Pandas is a Python library used for data manipulation and analysis.

It provides two main data structures:
- Series: one-dimensional labeled data.
- DataFrame: two-dimensional tabular data.

Install:

```powershell
python -m pip install pandas
```

Import:

```python
import pandas as pd
```

## 2. What is a Series?

A Series is a one-dimensional labeled array.

```python
import pandas as pd

sales = pd.Series([1000, 2000, 3000])

print(sales)
```

Output:
```text
0    1000
1    2000
2    3000
dtype: int64
```

The left side contains index labels. The right side contains values.

## 3. Create a Series with a custom index

```python
sales = pd.Series(
    [1000, 2000, 3000],
    index=["Jan", "Feb", "Mar"]
)

print(sales)
```

Output:
```text
Jan    1000
Feb    2000
Mar    3000
dtype: int64
```

## 4. Access Series values

```python
print(sales["Feb"])
```

Output:
```text
2000
```

Use `.iloc` for position-based access and `.loc` for label-based access.

```python
print(sales.iloc[0])
print(sales.loc["Mar"])
```

## 5. Series attributes

| Attribute | Purpose |
|---|---|
| `index` | Index labels |
| `values` | Underlying values |
| `dtype` | Data type |
| `shape` | Dimensions |
| `size` | Number of elements |
| `name` | Series name |

## 6. Series operations

```python
sales = pd.Series([1000, 2000, 3000])

print(sales.sum())
print(sales.mean())
print(sales.max())
print(sales.min())
```

## 7. Vectorized operations

```python
sales = pd.Series([1000, 2000, 3000])

print(sales * 1.10)
```

Output:
```text
0    1100.0
1    2200.0
2    3300.0
dtype: float64
```

## 8. Filtering a Series

```python
sales = pd.Series([1000, 2500, 1500, 3000])

print(sales[sales > 2000])
```

Output:
```text
1    2500
3    3000
dtype: int64
```

## 9. Missing values

Pandas commonly represents missing values as `NaN` or other missing-value markers.

```python
values = pd.Series([10, None, 30])

print(values.isna())
print(values.fillna(0))
```

Useful functions:
- `isna()` / `isnull()`
- `notna()` / `notnull()`
- `fillna()`
- `dropna()`

## 10. Apply a function

```python
names = pd.Series(["ravi", "priya", "arun"])

print(names.str.upper())
```

For custom functions:

```python
numbers = pd.Series([1, 2, 3])

print(numbers.apply(lambda x: x * 10))
```

## 11. Data Engineering applications

Series can be used for:
- Analyzing one column of data.
- Checking missing values.
- Calculating column statistics.
- Filtering transaction amounts.
- Transforming status or category values.

## 12. Interview questions

1. What is a Series? A one-dimensional labeled data structure.
2. What is the default index? A sequence beginning at zero.
3. What is `.iloc`? Position-based indexing.
4. What is `.loc`? Label-based indexing.
5. What is `dtype`? The data type of Series values.
6. How do you find missing values? Use `isna()`.
7. How do you replace missing values? Use `fillna()`.
8. How do you remove missing values? Use `dropna()`.
9. What is vectorization? Applying an operation to a collection without manually iterating through each element.
10. What is the difference between Series and DataFrame? Series is one-dimensional; DataFrame is two-dimensional.
