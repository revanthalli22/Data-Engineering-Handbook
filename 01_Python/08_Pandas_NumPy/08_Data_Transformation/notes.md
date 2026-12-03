# Pandas GroupBy and Aggregations – Practice Solutions

## Q1. Find total sales by city.

```python
import pandas as pd

df = pd.DataFrame({
    "city": ["Chennai", "Mumbai", "Chennai"],
    "sales": [1000, 2000, 1500]
})

print(df.groupby("city")["sales"].sum())
```
Output:
```text
city
Chennai    2500
Mumbai     2000
Name: sales, dtype: int64
```

## Q2. Find average sales by city.

```python
print(df.groupby("city")["sales"].mean())
```
Output:
```text
city
Chennai    1250.0
Mumbai     2000.0
Name: sales, dtype: float64
```

## Q3. Find maximum sales by city.

```python
print(df.groupby("city")["sales"].max())
```
Output:
```text
city
Chennai    1500
Mumbai     2000
Name: sales, dtype: int64
```

## Q4. Count transactions by city.

```python
print(df.groupby("city").size())
```
Output:
```text
city
Chennai    2
Mumbai     1
dtype: int64
```

## Q5. Group by city and category.

```python
df = pd.DataFrame({
    "city": ["Chennai", "Chennai", "Mumbai"],
    "category": ["A", "B", "A"],
    "sales": [100, 200, 300]
})

print(df.groupby(["city", "category"])["sales"].sum())
```
Output:
```text
city     category
Chennai  A           100
         B           200
Mumbai   A           300
Name: sales, dtype: int64
```

## Q6. Calculate sum and average together.

```python
print(df.groupby("city")["sales"].agg(["sum", "mean"]))
```
Output:
```text
          sum   mean
city
Chennai   300  150.0
Mumbai    300  300.0
```

## Q7. Use named aggregation.

```python
print(
    df.groupby("city").agg(
        total_sales=("sales", "sum"),
        average_sales=("sales", "mean")
    )
)
```
Output:
```text
         total_sales  average_sales
city
Chennai          300          150.0
Mumbai           300          300.0
```

## Q8. Reset the grouped index.

```python
result = df.groupby("city")["sales"].sum().reset_index()
print(result)
```
Output:
```text
      city  sales
0  Chennai    300
1   Mumbai    300
```

## Q9. Calculate city totals on each original row using transform.

```python
df["city_total"] = df.groupby("city")["sales"].transform("sum")
print(df)
```
Output:
```text
      city category  sales  city_total
0  Chennai        A    100         300
1  Chennai        B    200         300
2   Mumbai        A    300         300
```

## Q10. Filter cities with total sales above 300.

```python
result = df.groupby("city").filter(
    lambda group: group["sales"].sum() > 300
)

print(result)
```
Output:
```text
Empty DataFrame
Columns: [city, category, sales, city_total]
Index: []
```

## Q11. Find the number of unique customers per city.

```python
df = pd.DataFrame({
    "city": ["Chennai", "Chennai", "Mumbai"],
    "customer_id": [101, 102, 101]
})

print(df.groupby("city")["customer_id"].nunique())
```
Output:
```text
city
Chennai    2
Mumbai     1
Name: customer_id, dtype: int64
```

## Q12. Count successful and failed pipeline runs.

```python
df = pd.DataFrame({
    "status": ["SUCCESS", "FAILED", "SUCCESS", "SUCCESS"]
})

print(df.groupby("status").size())
```
Output:
```text
status
FAILED     1
SUCCESS    3
dtype: int64
```

## Q13. Find total records by pipeline.

```python
df = pd.DataFrame({
    "pipeline": ["Sales", "Sales", "Inventory"],
    "records": [1000, 500, 2000]
})

print(df.groupby("pipeline")["records"].sum())
```
Output:
```text
pipeline
Inventory    2000
Sales        1500
Name: records, dtype: int64
```

## Q14. Sort grouped sales descending.

```python
print(df.groupby("pipeline")["records"].sum().sort_values(ascending=False))
```
Output:
```text
pipeline
Inventory    2000
Sales        1500
Name: records, dtype: int64
```

## Q15. Explain `count()` versus `size()`.

**Answer:** `count()` counts non-missing values in a column. `size()` counts rows in each group, including rows where that column contains missing values.

## Q16. Explain `agg()` versus `transform()`.

**Answer:** `agg()` produces group-level summaries. `transform()` returns group-level calculations aligned with the original rows.

## Q17. How do you include missing grouping keys?

```python
df = pd.DataFrame({
    "city": ["Chennai", None, "Chennai"],
    "sales": [100, 200, 300]
})

print(df.groupby("city", dropna=False)["sales"].sum())
```
Output:
```text
city
Chennai    400
NaN        200
Name: sales, dtype: int64
```

## Q18. Find total sales by city and category.

```python
df = pd.DataFrame({
    "city": ["Chennai", "Chennai", "Mumbai"],
    "category": ["A", "B", "A"],
    "sales": [100, 200, 300]
})

print(df.groupby(["city", "category"])["sales"].sum())
```
Output:
```text
city     category
Chennai  A           100
         B           200
Mumbai   A           300
Name: sales, dtype: int64
```

## Q19. What is aggregation?

**Answer:** Aggregation summarizes multiple values using operations such as sum, count, average, minimum, or maximum.

## Q20. Give a Data Engineering use case for GroupBy.

**Answer:** Group pipeline execution records by pipeline name and status to calculate total runs, successful runs, failed runs, and processed record counts.
