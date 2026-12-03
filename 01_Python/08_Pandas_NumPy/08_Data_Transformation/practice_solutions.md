# Pandas Data Transformation – Practice Solutions

## Q1. Create a total amount column from quantity and unit price.

```python
import pandas as pd

df = pd.DataFrame({
    "quantity": [2, 3],
    "unit_price": [100, 200]
})

df["total_amount"] = df["quantity"] * df["unit_price"]
print(df)
```
Output:
```text
   quantity  unit_price  total_amount
0         2         100           200
1         3         200           600
```

## Q2. Convert names to uppercase.

```python
df = pd.DataFrame({"name": ["ravi", "priya"]})
df["name"] = df["name"].str.upper()
print(df)
```
Output:
```text
    name
0   RAVI
1  PRIYA
```

## Q3. Map status codes to descriptions.

```python
df = pd.DataFrame({"status": ["S", "F", "S"]})
df["description"] = df["status"].map({
    "S": "SUCCESS",
    "F": "FAILED"
})
print(df)
```
Output:
```text
  status description
0      S     SUCCESS
1      F      FAILED
2      S     SUCCESS
```

## Q4. Replace S and F with full status names.

```python
df = pd.DataFrame({"status": ["S", "F"]})
df["status"] = df["status"].replace({
    "S": "SUCCESS",
    "F": "FAILED"
})
print(df)
```
Output:
```text
    status
0  SUCCESS
1   FAILED
```

## Q5. Merge customers and orders using an inner join.

```python
customers = pd.DataFrame({
    "customer_id": [101, 102],
    "name": ["Ravi", "Priya"]
})

orders = pd.DataFrame({
    "customer_id": [101, 103],
    "amount": [1000, 2000]
})

print(customers.merge(orders, on="customer_id", how="inner"))
```
Output:
```text
   customer_id  name  amount
0          101  Ravi    1000
```

## Q6. Perform a left join.

```python
print(customers.merge(orders, on="customer_id", how="left"))
```
Output:
```text
   customer_id   name  amount
0          101   Ravi  1000.0
1          102  Priya     NaN
```

## Q7. Perform an outer join.

```python
print(customers.merge(orders, on="customer_id", how="outer"))
```
Output:
```text
   customer_id   name  amount
0          101   Ravi  1000.0
1          102  Priya     NaN
2          103    NaN  2000.0
```

## Q8. Concatenate two DataFrames row-wise.

```python
df1 = pd.DataFrame({"id": [1, 2]})
df2 = pd.DataFrame({"id": [3, 4]})

print(pd.concat([df1, df2], ignore_index=True))
```
Output:
```text
   id
0   1
1   2
2   3
3   4
```

## Q9. Concatenate two DataFrames column-wise.

```python
df1 = pd.DataFrame({"name": ["Ravi", "Priya"]})
df2 = pd.DataFrame({"city": ["Chennai", "Mumbai"]})

print(pd.concat([df1, df2], axis=1))
```
Output:
```text
    name     city
0   Ravi  Chennai
1  Priya   Mumbai
```

## Q10. Convert wide data into long format using melt.

```python
df = pd.DataFrame({
    "id": [101],
    "Jan": [100],
    "Feb": [200]
})

print(pd.melt(
    df,
    id_vars=["id"],
    var_name="month",
    value_name="sales"
))
```
Output:
```text
    id month  sales
0  101   Jan    100
1  101   Feb    200
```

## Q11. Create a pivot table.

```python
df = pd.DataFrame({
    "city": ["Chennai", "Chennai", "Mumbai"],
    "category": ["A", "B", "A"],
    "sales": [100, 200, 300]
})

print(pd.pivot_table(
    df,
    index="city",
    columns="category",
    values="sales",
    aggfunc="sum"
))
```
Output:
```text
category      A      B
city
Chennai   100.0  200.0
Mumbai    300.0    NaN
```

## Q12. Calculate tax at 18%.

```python
df = pd.DataFrame({"amount": [1000, 2000]})
df["tax"] = df["amount"] * 0.18
print(df)
```
Output:
```text
   amount    tax
0    1000  180.0
1    2000  360.0
```

## Q13. Calculate amount including tax.

```python
df["total"] = df["amount"] + df["tax"]
print(df)
```
Output:
```text
   amount    tax   total
0    1000  180.0  1180.0
1    2000  360.0  2360.0
```

## Q14. Find customers without orders.

```python
customers = pd.DataFrame({"id": [101, 102, 103]})
orders = pd.DataFrame({"id": [101, 103]})

print(customers[~customers["id"].isin(orders["id"])])
```
Output:
```text
    id
1  102
```

## Q15. Reorder columns.

```python
df = pd.DataFrame({
    "id": [101],
    "name": ["Ravi"],
    "amount": [1000]
})

print(df[["id", "amount", "name"]])
```
Output:
```text
    id  amount  name
0  101    1000  Ravi
```

## Q16. Explain merge versus concat.

**Answer:** `merge()` combines DataFrames using matching keys. `concat()` combines DataFrames along rows or columns.

## Q17. Explain pivot versus melt.

**Answer:** Pivot reshapes data from long to wide. Melt reshapes data from wide to long.

## Q18. What is a derived column?

**Answer:** A column calculated from existing columns using a formula or transformation.

## Q19. Why prefer vectorized Pandas operations?

**Answer:** They are usually more efficient and concise than applying Python-level loops to every row.

## Q20. Describe an ETL transformation using Pandas.

**Answer:** Read source files, standardize column names, clean missing values, convert data types, calculate derived fields, merge reference data, validate the output, and write the transformed dataset.
