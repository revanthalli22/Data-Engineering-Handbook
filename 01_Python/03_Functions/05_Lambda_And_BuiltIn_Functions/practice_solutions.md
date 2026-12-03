# Lambda and Built-in Functions – Practice Solutions

## Beginner Questions

### 1. Create a lambda function to calculate square.

```python
square = lambda x: x * x

print(square(5))
```

Output:

```text
25
```

### 2. Create a lambda function to add two numbers.

```python
add = lambda a, b: a + b

print(add(10, 20))
```

Output:

```text
30
```

### 3. Use lambda to check even or odd.

```python
check = lambda x: "Even" if x % 2 == 0 else "Odd"

print(check(7))
```

Output:

```text
Odd
```

### 4. Use map() to double numbers.

```python
numbers = [1, 2, 3]

result = list(map(lambda x: x * 2, numbers))

print(result)
```

Output:

```text
[2, 4, 6]
```

### 5. Use filter() to get even numbers.

```python
numbers = [1, 2, 3, 4, 5, 6]

result = list(filter(lambda x: x % 2 == 0, numbers))

print(result)
```

Output:

```text
[2, 4, 6]
```

### 6. Sort numbers in ascending order.

```python
numbers = [5, 1, 8, 2]

print(sorted(numbers))
```

Output:

```text
[1, 2, 5, 8]
```

### 7. Sort numbers in descending order.

```python
numbers = [5, 1, 8, 2]

print(sorted(numbers, reverse=True))
```

Output:

```text
[8, 5, 2, 1]
```

### 8. Use enumerate().

```python
names = ["A", "B", "C"]

for index, name in enumerate(names):
    print(index, name)
```

Output:

```text
0 A
1 B
2 C
```

### 9. Use zip().

```python
names = ["A", "B"]
scores = [90, 80]

print(list(zip(names, scores)))
```

Output:

```text
[('A', 90), ('B', 80)]
```

### 10. Use any() and all().

```python
values = [True, False, True]

print(any(values))
print(all(values))
```

Output:

```text
True
False
```

## Intermediate Questions

### 11. Convert all names to uppercase.

```python
names = ["rahul", "revanth"]

result = list(map(lambda x: x.upper(), names))

print(result)
```

Output:

```text
['RAHUL', 'REVANTH']
```

### 12. Filter positive numbers.

```python
numbers = [-2, 5, -1, 8]

result = list(filter(lambda x: x > 0, numbers))

print(result)
```

Output:

```text
[5, 8]
```

### 13. Sort employees by salary.

```python
employees = [
    {"name": "A", "salary": 30000},
    {"name": "B", "salary": 50000},
    {"name": "C", "salary": 40000}
]

result = sorted(employees, key=lambda x: x["salary"])

print(result)
```

Output:

```text
[{'name': 'A', 'salary': 30000}, {'name': 'C', 'salary': 40000}, {'name': 'B', 'salary': 50000}]
```

### 14. Extract names using map().

```python
employees = [
    {"id": 1, "name": "Rahul"},
    {"id": 2, "name": "Revanth"}
]

result = list(map(lambda x: x["name"], employees))

print(result)
```

Output:

```text
['Rahul', 'Revanth']
```

## Data Engineering Questions

### 15. Filter successful transactions.

```python
transactions = [
    {"id": 1, "status": "SUCCESS"},
    {"id": 2, "status": "FAILED"},
    {"id": 3, "status": "SUCCESS"}
]

result = list(
    filter(lambda x: x["status"] == "SUCCESS", transactions)
)

print(result)
```

Output:

```text
[{'id': 1, 'status': 'SUCCESS'}, {'id': 3, 'status': 'SUCCESS'}]
```

### 16. Extract transaction amounts.

```python
transactions = [
    {"amount": 1000},
    {"amount": 2000},
    {"amount": 3000}
]

result = list(map(lambda x: x["amount"], transactions))

print(result)
```

Output:

```text
[1000, 2000, 3000]
```

### 17. Sort transactions by amount.

```python
transactions = [
    {"id": 1, "amount": 3000},
    {"id": 2, "amount": 1000},
    {"id": 3, "amount": 2000}
]

result = sorted(transactions, key=lambda x: x["amount"])

print(result)
```

Output:

```text
[{'id': 2, 'amount': 1000}, {'id': 3, 'amount': 2000}, {'id': 1, 'amount': 3000}]
```

### 18. Check whether all records are valid.

```python
records = [
    {"id": 1},
    {"id": 2},
    {"id": 3}
]

result = all(record.get("id") is not None for record in records)

print(result)
```

Output:

```text
True
```

## Interview Questions

1. What is lambda?
2. What is the difference between lambda and def?
3. What is map()?
4. What is filter()?
5. Explain map() vs filter().
6. What is sorted()?
7. How does the key parameter work in sorted()?
8. What is enumerate()?
9. What is zip()?
10. Explain any() and all().
11. Why does map() return an iterator?
12. When should we prefer a normal function over lambda?

## Revision Challenge

Given a list of transaction records:

- Keep only successful transactions.
- Extract the transaction amounts.
- Calculate the total.

Expected output:

```text
4000
```

Solution:

```python
transactions = [
    {"amount": 1000, "status": "SUCCESS"},
    {"amount": 2000, "status": "FAILED"},
    {"amount": 3000, "status": "SUCCESS"}
]

successful = filter(
    lambda x: x["status"] == "SUCCESS",
    transactions
)

amounts = map(lambda x: x["amount"], successful)

print(sum(amounts))
```
