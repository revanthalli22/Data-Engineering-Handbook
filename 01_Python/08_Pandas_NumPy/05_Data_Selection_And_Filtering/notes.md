# Pandas Data Selection and Filtering

## 1. Why select and filter data?

Real-world datasets can contain millions of rows and many columns. We often need only specific records or columns.

Examples:
- Select customer names.
- Find orders above ₹5,000.
- Find failed pipeline records.
- Extract records for a particular date.
- Select multiple conditions.

## 2. Select one column

```python
df["customer_name"]
```

Returns a Series.

## 3. Select multiple columns

```python
df[["customer_name", "amount"]]
```

Returns a DataFrame.

## 4. Use `loc`

`.loc` selects rows and columns using labels.

```python
df.loc[0]
df.loc[0, "customer_name"]
df.loc[:, ["customer_name", "amount"]]
```

## 5. Use `iloc`

`.iloc` selects using integer positions.

```python
df.iloc[0]
df.iloc[0, 1]
df.iloc[:, 0:2]
```

## 6. Filter with one condition

```python
df[df["amount"] > 5000]
```

Returns records where the amount is greater than 5000.

## 7. Multiple conditions

Use:
- `&` for AND.
- `|` for OR.
- `~` for NOT.

Example:

```python
df[
    (df["amount"] > 5000) &
    (df["city"] == "Chennai")
]
```

Always place each condition inside parentheses.

## 8. Filter using `isin()`

```python
df[df["city"].isin(["Chennai", "Bangalore"])]
```

Useful when checking against multiple possible values.

## 9. Filter using `between()`

```python
df[df["amount"].between(1000, 5000)]
```

The default includes both endpoints.

## 10. Filter text

```python
df[df["customer_name"].str.contains("ra", case=False, na=False)]
```

`na=False` treats missing text values as non-matches.

## 11. Filter missing values

```python
df[df["city"].isna()]
df[df["city"].notna()]
```

Do not use `== None` or `== np.nan` for normal missing-value checks.

## 12. Query method

```python
df.query("amount > 5000")
```

For a variable:

```python
minimum_amount = 5000
df.query("amount > @minimum_amount")
```

## 13. Sort filtered data

```python
df[df["amount"] > 1000].sort_values(
    "amount",
    ascending=False
)
```

## 14. Select rows by date

```python
df["order_date"] = pd.to_datetime(df["order_date"])

df[df["order_date"] >= "2026-12-01"]
```

## 15. Data Engineering applications

- Extract failed records for investigation.
- Select records for a particular batch.
- Filter invalid transactions.
- Find records for a particular source system.
- Extract data for incremental processing.

## 16. Interview questions

1. What is `loc`? Label-based selection.
2. What is `iloc`? Position-based selection.
3. What is Boolean filtering? Filtering with True/False conditions.
4. What does `isin()` do? Checks whether values belong to a given collection.
5. What does `between()` do? Selects values within a range.
6. What is `query()`? Filters using a query expression.
7. What is the purpose of `na=False` in `str.contains()`? Treats missing text values as False.
8. What is the difference between `&` and `and` in Pandas conditions? Use element-wise `&` for Series conditions.
9. How do you select multiple columns? Pass a list of column names.
10. How do you filter dates? Convert the column to datetime and apply date conditions.
