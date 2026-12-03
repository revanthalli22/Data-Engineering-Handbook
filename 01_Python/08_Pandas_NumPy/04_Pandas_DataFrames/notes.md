# Pandas DataFrames

## 1. What is a DataFrame?

A DataFrame is a two-dimensional labeled data structure containing rows and columns.

It is similar to:
- A database table.
- An Excel worksheet.
- A SQL query result.

Example:

```python
import pandas as pd

data = {
    "customer_id": [101, 102, 103],
    "name": ["Ravi", "Priya", "Arun"],
    "city": ["Chennai", "Bangalore", "Hyderabad"]
}

df = pd.DataFrame(data)

print(df)
```

## 2. Create a DataFrame

From a dictionary:

```python
df = pd.DataFrame({
    "id": [1, 2],
    "amount": [100, 200]
})
```

From a list of dictionaries:

```python
records = [
    {"id": 1, "amount": 100},
    {"id": 2, "amount": 200}
]

df = pd.DataFrame(records)
```

## 3. Read data from files

CSV:

```python
df = pd.read_csv("customers.csv")
```

JSON:

```python
df = pd.read_json("customers.json")
```

Excel:

```python
df = pd.read_excel("customers.xlsx")
```

For Excel support, install `openpyxl` when needed:

```powershell
python -m pip install openpyxl
```

## 4. Inspect a DataFrame

| Method or attribute | Purpose |
|---|---|
| `head()` | First rows |
| `tail()` | Last rows |
| `shape` | Row and column counts |
| `columns` | Column names |
| `dtypes` | Data types |
| `info()` | Structure and non-null counts |
| `describe()` | Numeric summary |
| `sample()` | Random sample of rows |

## 5. Select columns

```python
print(df["name"])
print(df[["name", "city"]])
```

One column returns a Series. Selecting a list of columns returns a DataFrame.

## 6. Add a column

```python
df["country"] = "India"
```

## 7. Update a column

```python
df["city"] = df["city"].str.upper()
```

## 8. Remove a column

```python
df = df.drop(columns=["country"])
```

`drop()` returns a new DataFrame by default. Assign the result to retain the change.

## 9. Rename columns

```python
df = df.rename(columns={"name": "customer_name"})
```

## 10. Add and remove rows

Add a row by assigning through `.loc`:

```python
df.loc[len(df)] = [104, "Kiran", "Chennai"]
```

For repeated row construction, build a list of records and create the DataFrame once rather than repeatedly appending individual rows.

Remove rows:

```python
df = df.drop(index=0)
```

## 11. DataFrame data types

```python
print(df.dtypes)
```

Convert a column:

```python
df["customer_id"] = df["customer_id"].astype(int)
```

For dates:

```python
df["order_date"] = pd.to_datetime(df["order_date"])
```

## 12. Export data

CSV:

```python
df.to_csv("output.csv", index=False)
```

JSON:

```python
df.to_json("output.json", orient="records", indent=2)
```

Excel:

```python
df.to_excel("output.xlsx", index=False)
```

## 13. Data Engineering applications

- Read source files.
- Inspect incoming datasets.
- Standardize columns.
- Validate schemas.
- Export transformed records.
- Prepare data for analytics and reporting.

## 14. Interview questions

1. What is a DataFrame? A two-dimensional labeled data structure.
2. How do you create one? Use `pd.DataFrame()`.
3. How do you read a CSV? `pd.read_csv()`.
4. What does `head()` do? Displays the first rows.
5. What does `info()` do? Shows column names, data types, and non-null counts.
6. What does `describe()` do? Produces descriptive statistics.
7. How do you rename a column? Use `rename()`.
8. How do you remove a column? Use `drop(columns=...)`.
9. How do you change a data type? Use `astype()`.
10. What does `index=False` do when exporting? Prevents writing the DataFrame index as an extra column.
