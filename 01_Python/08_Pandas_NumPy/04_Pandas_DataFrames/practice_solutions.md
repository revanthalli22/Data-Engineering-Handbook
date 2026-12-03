# Pandas DataFrames – Practice Solutions

## Q1. Create a DataFrame with customer ID and name.

```python
import pandas as pd

df = pd.DataFrame({
    "customer_id": [101, 102],
    "name": ["Ravi", "Priya"]
})

print(df)
```
Output:
```text
   customer_id   name
0          101   Ravi
1          102  Priya
```

## Q2. Display the first two rows.

```python
print(df.head(2))
```
Output:
```text
   customer_id   name
0          101   Ravi
1          102  Priya
```

## Q3. Find the shape.

```python
print(df.shape)
```
Output:
```text
(2, 2)
```

## Q4. Display column names.

```python
print(df.columns.tolist())
```
Output:
```text
['customer_id', 'name']
```

## Q5. Select the name column.

```python
print(df["name"])
```
Output:
```text
0     Ravi
1    Priya
Name: name, dtype: object
```

## Q6. Add a city column.

```python
df["city"] = ["Chennai", "Bangalore"]
print(df)
```
Output:
```text
   customer_id   name       city
0          101   Ravi    Chennai
1          102  Priya  Bangalore
```

## Q7. Rename name to customer_name.

```python
df = df.rename(columns={"name": "customer_name"})
print(df.columns.tolist())
```
Output:
```text
['customer_id', 'customer_name', 'city']
```

## Q8. Remove the city column.

```python
df = df.drop(columns=["city"])
print(df.columns.tolist())
```
Output:
```text
['customer_id', 'customer_name']
```

## Q9. Find the data types.

```python
print(df.dtypes)
```
Output:
```text
customer_id        int64
customer_name     object
dtype: object
```

## Q10. Create a DataFrame from a list of dictionaries.

```python
records = [
    {"id": 1, "amount": 100},
    {"id": 2, "amount": 200}
]

df = pd.DataFrame(records)
print(df)
```
Output:
```text
   id  amount
0   1     100
1   2     200
```

## Q11. Calculate the total amount.

```python
print(df["amount"].sum())
```
Output:
```text
300
```

## Q12. Sort by amount descending.

```python
print(df.sort_values("amount", ascending=False))
```
Output:
```text
   id  amount
1   2     200
0   1     100
```

## Q13. Convert amount from text to integer.

```python
df = pd.DataFrame({"amount": ["100", "200"]})
df["amount"] = df["amount"].astype(int)
print(df.dtypes)
```
Output:
```text
amount    int64
dtype: object
```

## Q14. Find missing values per column.

```python
df = pd.DataFrame({
    "id": [1, 2],
    "city": ["Chennai", None]
})

print(df.isna().sum())
```
Output:
```text
id      0
city    1
dtype: int64
```

## Q15. Remove duplicate rows.

```python
df = pd.DataFrame({
    "id": [1, 1, 2]
})

print(df.drop_duplicates())
```
Output:
```text
   id
0   1
2   2
```

## Q16. Convert a date column to datetime.

```python
df = pd.DataFrame({"date": ["2026-12-01"]})
df["date"] = pd.to_datetime(df["date"])
print(df.dtypes)
```
Output:
```text
date    datetime64[ns]
dtype: object
```

## Q17. Export a DataFrame to CSV without the index.

```python
df.to_csv("output.csv", index=False)
```
Output: Creates `output.csv` in the current working directory.

## Q18. What is the difference between Series and DataFrame?

**Answer:** Series is one-dimensional; DataFrame is two-dimensional.

## Q19. What does `info()` show?

**Answer:** DataFrame structure, columns, data types, non-null counts, and memory usage.

## Q20. What does `describe()` show?

**Answer:** Descriptive statistics such as count, mean, standard deviation, minimum, quartiles, and maximum for applicable columns.
