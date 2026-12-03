# Pandas Data Cleaning – Practice Solutions

## Q1. Find missing values in each column.

```python
import pandas as pd

df = pd.DataFrame({
    "id": [1, 2, 3],
    "city": ["Chennai", None, "Mumbai"]
})

print(df.isna().sum())
```
Output:
```text
id      0
city    1
dtype: int64
```

## Q2. Fill missing city values with UNKNOWN.

```python
df["city"] = df["city"].fillna("UNKNOWN")
print(df)
```
Output:
```text
   id     city
0   1  Chennai
1   2  UNKNOWN
2   3   Mumbai
```

## Q3. Remove rows containing missing values.

```python
df = pd.DataFrame({
    "id": [1, 2, 3],
    "city": ["Chennai", None, "Mumbai"]
})

print(df.dropna())
```
Output:
```text
   id     city
0   1  Chennai
2   3   Mumbai
```

## Q4. Remove duplicate rows.

```python
df = pd.DataFrame({"id": [1, 1, 2]})
print(df.drop_duplicates())
```
Output:
```text
   id
0   1
2   2
```

## Q5. Remove duplicate customer IDs.

```python
df = pd.DataFrame({
    "customer_id": [101, 101, 102],
    "name": ["Ravi", "Ravi", "Priya"]
})

print(df.drop_duplicates(subset=["customer_id"]))
```
Output:
```text
   customer_id   name
0          101   Ravi
2          102  Priya
```

## Q6. Remove leading and trailing spaces.

```python
df = pd.DataFrame({"name": [" Ravi ", " Priya "]})
df["name"] = df["name"].str.strip()
print(df)
```
Output:
```text
    name
0   Ravi
1  Priya
```

## Q7. Convert names to uppercase.

```python
df["name"] = df["name"].str.upper()
print(df)
```
Output:
```text
    name
0   RAVI
1  PRIYA
```

## Q8. Replace Madras with Chennai.

```python
df = pd.DataFrame({"city": ["Madras", "Mumbai"]})
df["city"] = df["city"].replace("Madras", "Chennai")
print(df)
```
Output:
```text
      city
0  Chennai
1   Mumbai
```

## Q9. Convert amount to numeric.

```python
df = pd.DataFrame({"amount": ["100", "200", "invalid"]})
df["amount"] = pd.to_numeric(df["amount"], errors="coerce")
print(df)
```
Output:
```text
   amount
0   100.0
1   200.0
2     NaN
```

## Q10. Convert order date to datetime.

```python
df = pd.DataFrame({"date": ["2026-12-01", "invalid"]})
df["date"] = pd.to_datetime(df["date"], errors="coerce")
print(df)
```
Output:
```text
        date
0 2026-12-01
1        NaT
```

## Q11. Find records with negative amounts.

```python
df = pd.DataFrame({"amount": [100, -50, 200]})
print(df[df["amount"] < 0])
```
Output:
```text
   amount
1     -50
```

## Q12. Separate valid and invalid customer records.

```python
df = pd.DataFrame({
    "id": [101, None, 103],
    "name": ["Ravi", "Priya", "Arun"]
})

valid = df[df["id"].notna()]
invalid = df[df["id"].isna()]

print("Valid:")
print(valid)
print("Invalid:")
print(invalid)
```
Output:
```text
Valid:
      id  name
0  101.0  Ravi
2  103.0  Arun
Invalid:
   id   name
1 NaN  Priya
```

## Q13. Find total missing values.

```python
df = pd.DataFrame({
    "id": [1, None],
    "city": [None, "Chennai"]
})

print(df.isna().sum().sum())
```
Output:
```text
2
```

## Q14. Replace empty strings with missing values.

```python
import numpy as np

s = pd.Series(["Chennai", "", "Mumbai"])
print(s.replace("", np.nan))
```
Output:
```text
0    Chennai
1        NaN
2     Mumbai
dtype: object
```

## Q15. What does `errors="coerce"` mean?

**Answer:** Invalid values are converted into missing values rather than raising a conversion exception.

## Q16. What is an IQR?

**Answer:** Interquartile range, calculated as Q3 minus Q1. It is commonly used in statistical outlier detection.

## Q17. What is the difference between `isna()` and `notna()`?

**Answer:** `isna()` identifies missing values; `notna()` identifies non-missing values.

## Q18. Why should we not replace every missing value with zero?

**Answer:** Missing and zero can have different business meanings. Replacing all missing values with zero may create incorrect calculations.

## Q19. How do you standardize column names?

```python
df = pd.DataFrame(columns=["Customer ID", "Order Date"])

df.columns = (
    df.columns.str.strip()
    .str.lower()
    .str.replace(" ", "_")
)

print(df.columns.tolist())
```
Output:
```text
['customer_id', 'order_date']
```

## Q20. Why separate invalid records in an ETL pipeline?

**Answer:** It prevents invalid data from silently entering downstream tables and supports error reporting, investigation, and reprocessing.
