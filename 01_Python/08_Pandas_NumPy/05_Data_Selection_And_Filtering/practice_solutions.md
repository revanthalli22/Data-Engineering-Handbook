# Data Selection and Filtering – Practice Solutions

## Q1. Select the customer_name column.

```python
import pandas as pd

df = pd.DataFrame({
    "customer_name": ["Ravi", "Priya"],
    "amount": [1000, 2000]
})

print(df["customer_name"])
```
Output:
```text
0     Ravi
1    Priya
Name: customer_name, dtype: object
```

## Q2. Select customer_name and amount.

```python
print(df[["customer_name", "amount"]])
```
Output:
```text
  customer_name  amount
0          Ravi    1000
1         Priya    2000
```

## Q3. Select the first row using loc.

```python
print(df.loc[0])
```
Output:
```text
customer_name    Ravi
amount           1000
Name: 0, dtype: object
```

## Q4. Select the first row using iloc.

```python
print(df.iloc[0])
```
Output:
```text
customer_name    Ravi
amount           1000
Name: 0, dtype: object
```

## Q5. Filter amounts greater than 1000.

```python
print(df[df["amount"] > 1000])
```
Output:
```text
  customer_name  amount
1         Priya    2000
```

## Q6. Filter amounts greater than or equal to 1500.

```python
print(df[df["amount"] >= 1500])
```
Output:
```text
  customer_name  amount
1         Priya    2000
```

## Q7. Filter successful records.

```python
df = pd.DataFrame({
    "id": [1, 2, 3],
    "status": ["SUCCESS", "FAILED", "SUCCESS"]
})

print(df[df["status"] == "SUCCESS"])
```
Output:
```text
   id  status
0   1  SUCCESS
2   3  SUCCESS
```

## Q8. Filter two cities using isin.

```python
df = pd.DataFrame({
    "city": ["Chennai", "Mumbai", "Bangalore"]
})

print(df[df["city"].isin(["Chennai", "Mumbai"])])
```
Output:
```text
      city
0  Chennai
1   Mumbai
```

## Q9. Filter values between 100 and 300.

```python
df = pd.DataFrame({"amount": [50, 100, 200, 300, 400]})
print(df[df["amount"].between(100, 300)])
```
Output:
```text
   amount
1     100
2     200
3     300
```

## Q10. Filter names containing 'ra'.

```python
df = pd.DataFrame({"name": ["Ravi", "Priya", "Arun"]})
print(df[df["name"].str.contains("ra", case=False, na=False)])
```
Output:
```text
    name
0   Ravi
1  Priya
```

## Q11. Filter using AND.

```python
df = pd.DataFrame({
    "city": ["Chennai", "Chennai", "Mumbai"],
    "amount": [1000, 3000, 4000]
})

print(df[(df["city"] == "Chennai") & (df["amount"] > 2000)])
```
Output:
```text
      city  amount
1  Chennai    3000
```

## Q12. Filter using OR.

```python
print(df[(df["city"] == "Chennai") | (df["city"] == "Mumbai")])
```
Output:
```text
      city  amount
0  Chennai    1000
1  Chennai    3000
2   Mumbai    4000
```

## Q13. Filter using NOT.

```python
print(df[~(df["city"] == "Mumbai")])
```
Output:
```text
      city  amount
0  Chennai    1000
1  Chennai    3000
```

## Q14. Use query to find amounts greater than 2000.

```python
print(df.query("amount > 2000"))
```
Output:
```text
      city  amount
1  Chennai    3000
2   Mumbai    4000
```

## Q15. Find missing city values.

```python
df = pd.DataFrame({"city": ["Chennai", None, "Mumbai"]})
print(df[df["city"].isna()])
```
Output:
```text
   city
1  None
```

## Q16. Select two columns using loc.

```python
df = pd.DataFrame({
    "name": ["Ravi", "Priya"],
    "amount": [100, 200],
    "city": ["Chennai", "Mumbai"]
})

print(df.loc[:, ["name", "amount"]])
```
Output:
```text
    name  amount
0   Ravi     100
1  Priya     200
```

## Q17. Sort amounts in descending order.

```python
print(df.sort_values("amount", ascending=False))
```
Output:
```text
    name  amount     city
1  Priya     200   Mumbai
0   Ravi     100  Chennai
```

## Q18. Explain loc versus iloc.

**Answer:** `loc` uses labels; `iloc` uses integer positions.

## Q19. Why use parentheses around Pandas conditions?

**Answer:** They ensure each comparison is evaluated correctly before applying element-wise logical operators such as `&` and `|`.

## Q20. Find successful orders with amount greater than 1000.

```python
df = pd.DataFrame({
    "id": [1, 2, 3],
    "amount": [500, 2000, 3000],
    "status": ["SUCCESS", "SUCCESS", "FAILED"]
})

result = df[
    (df["status"] == "SUCCESS") &
    (df["amount"] > 1000)
]

print(result)
```
Output:
```text
   id  amount  status
1   2    2000  SUCCESS
