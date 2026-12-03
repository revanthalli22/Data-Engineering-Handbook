# Return Statement – Practice Solutions

## Beginner Questions

### 1. Return the sum of two numbers.

```python
def add(a, b):
    return a + b

print(add(10, 20))
```

Output:

```text
30
```

### 2. Return the square of a number.

```python
def square(number):
    return number ** 2

print(square(5))
```

Output:

```text
25
```

### 3. Return a greeting message.

```python
def greet(name):
    return "Hello " + name

print(greet("Revanth"))
```

Output:

```text
Hello Revanth
```

### 4. Return True if a number is even.

```python
def is_even(number):
    return number % 2 == 0

print(is_even(8))
```

Output:

```text
True
```

### 5. Return the maximum value.

```python
def maximum(numbers):
    return max(numbers)

print(maximum([10, 50, 30]))
```

Output:

```text
50
```

### 6. Return a list of numbers.

```python
def get_numbers():
    return [1, 2, 3, 4]

print(get_numbers())
```

Output:

```text
[1, 2, 3, 4]
```

### 7. Return two calculated values.

```python
def calculate(a, b):
    return a + b, a * b

print(calculate(5, 4))
```

Output:

```text
(9, 20)
```

### 8. Return a dictionary.

```python
def employee():
    return {"id": 101, "name": "Rahul"}

print(employee())
```

Output:

```text
{'id': 101, 'name': 'Rahul'}
```

## Intermediate Questions

### 9. Return the average of numbers.

```python
def average(numbers):
    if not numbers:
        return None

    return sum(numbers) / len(numbers)

print(average([10, 20, 30]))
```

Output:

```text
20.0
```

### 10. Return only positive numbers.

```python
def positive(numbers):
    result = []

    for number in numbers:
        if number > 0:
            result.append(number)

    return result

print(positive([-2, 5, -1, 8]))
```

Output:

```text
[5, 8]
```

### 11. Return the number of records.

```python
def count_records(records):
    return len(records)

print(count_records([101, 102, 103]))
```

Output:

```text
3
```

### 12. Return a status based on amount.

```python
def check_amount(amount):
    if amount >= 1000:
        return "High"
    return "Low"

print(check_amount(1500))
```

Output:

```text
High
```

### 13. Return the total of a list.

```python
def total(numbers):
    result = 0

    for number in numbers:
        result += number

    return result

print(total([10, 20, 30]))
```

Output:

```text
60
```

## Data Engineering Questions

### 14. Return only successful transactions.

```python
def successful_transactions(records):
    result = []

    for record in records:
        if record["status"] == "SUCCESS":
            result.append(record)

    return result

records = [
    {"id": 1, "status": "SUCCESS"},
    {"id": 2, "status": "FAILED"},
    {"id": 3, "status": "SUCCESS"}
]

print(successful_transactions(records))
```

Output:

```text
[{'id': 1, 'status': 'SUCCESS'}, {'id': 3, 'status': 'SUCCESS'}]
```

### 15. Return a record count and total amount.

```python
def summarize(records):
    return {
        "count": len(records),
        "total": sum(record["amount"] for record in records)
    }

records = [
    {"amount": 1000},
    {"amount": 2000}
]

print(summarize(records))
```

Output:

```text
{'count': 2, 'total': 3000}
```

### 16. Return validation errors.

```python
def validate(record):
    errors = []

    if not record.get("id"):
        errors.append("Missing ID")

    if not record.get("name"):
        errors.append("Missing Name")

    return errors

print(validate({"id": 101}))
```

Output:

```text
['Missing Name']
```

### 17. Find a customer by ID.

```python
def find_customer(records, customer_id):
    for record in records:
        if record["id"] == customer_id:
            return record

    return None

customers = [
    {"id": 1, "name": "A"},
    {"id": 2, "name": "B"}
]

print(find_customer(customers, 2))
```

Output:

```text
{'id': 2, 'name': 'B'}
```

## Interview Questions

1. What does return do?
2. Why is return different from print?
3. What does Python return if no return statement exists?
4. Can a function return multiple values?
5. How are multiple return values represented?
6. Can a function return a dictionary?
7. What is an early return?
8. Can we return None?
9. What happens to statements after return?
10. How can return be used in data validation?

## Revision Challenge

Write a function that accepts transaction records and returns a dictionary containing:

- Total number of records.
- Number of successful records.
- Total successful transaction amount.

Expected output:

```text
{
    'total_records': 3,
    'successful_records': 2,
    'successful_amount': 4000
}
```

Solution:

```python
def transaction_summary(records):
    successful = [
        record for record in records
        if record["status"] == "SUCCESS"
    ]

    return {
        "total_records": len(records),
        "successful_records": len(successful),
        "successful_amount": sum(
            record["amount"] for record in successful
        )
    }

records = [
    {"amount": 1000, "status": "SUCCESS"},
    {"amount": 2000, "status": "FAILED"},
    {"amount": 3000, "status": "SUCCESS"}
]

print(transaction_summary(records))
```
