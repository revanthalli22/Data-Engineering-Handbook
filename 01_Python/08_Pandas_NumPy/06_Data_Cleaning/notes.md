# Pandas Data Cleaning

## 1. What is data cleaning?

Data cleaning is the process of identifying and correcting data-quality issues before using data for analysis or further processing.

Common problems:
- Missing values.
- Duplicate records.
- Incorrect data types.
- Extra spaces.
- Inconsistent text formats.
- Invalid values.
- Incorrect date formats.

## 2. Inspect missing values

```python
df.isna()
df.isna().sum()
df.isna().sum().sum()
```

These identify missing values per cell, per column, and across the entire DataFrame.

## 3. Remove missing values

```python
df.dropna()
```

Remove rows only when selected columns are missing:

```python
df.dropna(subset=["customer_id"])
```

Remove columns containing missing values:

```python
df.dropna(axis=1)
```

`dropna()` returns a new DataFrame by default.

## 4. Fill missing values

```python
df["city"] = df["city"].fillna("UNKNOWN")
df["amount"] = df["amount"].fillna(0)
```

Fill using the mean:

```python
df["amount"] = df["amount"].fillna(df["amount"].mean())
```

Fill using the median:

```python
df["amount"] = df["amount"].fillna(df["amount"].median())
```

Choose a replacement based on business meaning. Replacing missing values with zero is not always correct.

## 5. Remove duplicate records

```python
df.duplicated()
df.duplicated().sum()
df.drop_duplicates()
```

For a business key:

```python
df.drop_duplicates(subset=["customer_id"])
```

Choose the appropriate `keep` option:
- `"first"`: retain first occurrence.
- `"last"`: retain last occurrence.
- `False`: remove all duplicated occurrences.

## 6. Clean text columns

Remove leading and trailing spaces:

```python
df["name"] = df["name"].str.strip()
```

Convert to uppercase:

```python
df["name"] = df["name"].str.upper()
```

Convert to lowercase:

```python
df["name"] = df["name"].str.lower()
```

Replace text:

```python
df["city"] = df["city"].str.replace("Madras", "Chennai")
```

## 7. Correct data types

```python
df["amount"] = pd.to_numeric(df["amount"], errors="coerce")
```

`errors="coerce"` converts invalid numeric values to missing values.

Convert dates:

```python
df["order_date"] = pd.to_datetime(
    df["order_date"],
    errors="coerce"
)
```

## 8. Handle invalid values

```python
df.loc[df["amount"] < 0, "amount"] = None
```

For more complex rules, create a Boolean validation condition and separate valid and invalid records.

## 9. Rename columns

```python
df.columns = df.columns.str.strip().str.lower()
```

Replace spaces:

```python
df.columns = df.columns.str.replace(" ", "_")
```

## 10. Detect outliers

A simple IQR approach:

- Q1 = 25th percentile.
- Q3 = 75th percentile.
- IQR = Q3 − Q1.
- Lower bound = Q1 − 1.5 × IQR.
- Upper bound = Q3 + 1.5 × IQR.

Outliers are not automatically errors. Investigate them before removing or changing records.

## 11. Valid and invalid record separation

```python
valid = df[df["customer_id"].notna()]
invalid = df[df["customer_id"].isna()]
```

This is useful in ETL pipelines where rejected records need to be reported or reprocessed.

## 12. Data Engineering cleaning workflow

1. Read source data.
2. Inspect the schema and record counts.
3. Identify missing values.
4. Check duplicate business keys.
5. Standardize strings and column names.
6. Convert data types.
7. Validate business rules.
8. Separate valid and invalid records.
9. Compare input and output counts.
10. Save cleaned output and quality metrics.

## 13. Interview questions

1. What is data cleaning? Identifying and correcting data-quality issues.
2. How do you find missing values? `isna()`.
3. How do you fill missing values? `fillna()`.
4. How do you remove missing rows? `dropna()`.
5. How do you identify duplicates? `duplicated()`.
6. How do you remove duplicates? `drop_duplicates()`.
7. What does `errors="coerce"` do? Converts invalid conversions into missing values.
8. Why use `str.strip()`? Removes leading and trailing whitespace.
9. What is an outlier? A value unusually far from the general distribution.
10. Why separate invalid records? To prevent bad data from silently entering downstream tables and to support investigation.
