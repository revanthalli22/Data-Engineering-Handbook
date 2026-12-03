# *args and **kwargs – Practice Solutions

## Beginner Questions

### 1. Create a function that accepts any number of positional arguments.

```python
def display(*args):
    print(args)

display(10, 20, 30)
```

Output:

```text
(10, 20, 30)
```

### 2. Add all values using *args.

```python
def add(*args):
    return sum(args)

print(add(10, 20, 30))
```

Output:

```text
60
```

### 3. Find the maximum using *args.

```python
def maximum(*args):
    return max(args)

print(maximum(10, 50, 30))
```

Output:

```text
50
```

### 4. Display all keyword arguments.

```python
def display(**kwargs):
    print(kwargs)

display(name="Revanth", role="Engineer")
```

Output:

```text
{'name': 'Revanth', 'role': 'Engineer'}
```

### 5. Access a keyword argument.

```python
def display(**kwargs):
    print(kwargs["name"])

display(name="Revanth")
```

Output:

```text
Revanth
```

### 6. Iterate through keyword arguments.

```python
def display(**kwargs):
    for key, value in kwargs.items():
        print(key, value)

display(name="Rahul", city="Chennai")
```

Output:

```text
name Rahul
city Chennai
```

### 7. Use both args and kwargs.

```python
def process(*args, **kwargs):
    print(args)
    print(kwargs)

process(10, 20, name="Revanth")
```

Output:

```text
(10, 20)
{'name': 'Revanth'}
```

### 8. Calculate average using args.

```python
def average(*args):
    if not args:
        return 0

    return sum(args) / len(args)

print(average(10, 20, 30))
```

Output:

```text
20.0
```

## Intermediate Questions

### 9. Unpack a list into a function.

```python
def add(a, b, c):
    return a + b + c

values = [10, 20, 30]

print(add(*values))
```

Output:

```text
60
```

### 10. Unpack a dictionary into a function.

```python
def employee(name, role):
    print(name, role)

details = {"name": "Revanth", "role": "Engineer"}

employee(**details)
```

Output:

```text
Revanth Engineer
```

### 11. Use kwargs to configure batch size.

```python
def configure(**kwargs):
    batch_size = kwargs.get("batch_size", 1000)
    print(batch_size)

configure(batch_size=2000)
```

Output:

```text
2000
```

### 12. Use a default batch size.

```python
def configure(**kwargs):
    batch_size = kwargs.get("batch_size", 1000)
    print(batch_size)

configure()
```

Output:

```text
1000
```

## Data Engineering Questions

### 13. Create a flexible ETL configuration.

```python
def etl_config(source, target, **options):
    print("Source:", source)
    print("Target:", target)
    print("Options:", options)

etl_config(
    "PostgreSQL",
    "Azure SQL",
    batch_size=1000,
    retry_count=3
)
```

Output:

```text
Source: PostgreSQL
Target: Azure SQL
Options: {'batch_size': 1000, 'retry_count': 3}
```

### 14. Create a flexible logging function.

```python
def log(message, **metadata):
    print(message)

    for key, value in metadata.items():
        print(key, value)

log(
    "Pipeline completed",
    status="SUCCESS",
    records=5000
)
```

Output:

```text
Pipeline completed
status SUCCESS
records 5000
```

### 15. Calculate total transaction amount using args.

```python
def transaction_total(*amounts):
    return sum(amounts)

print(transaction_total(1000, 2000, 3000))
```

Output:

```text
6000
```

### 16. Count successful records using kwargs.

```python
def count_records(**records):
    return sum(
        1 for status in records.values()
        if status == "SUCCESS"
    )

print(count_records(
    record1="SUCCESS",
    record2="FAILED",
    record3="SUCCESS"
))
```

Output:

```text
2
```

## Interview Questions

1. What is *args?
2. What is **kwargs?
3. What is the difference between them?
4. What data type is args?
5. What data type is kwargs?
6. Can both be used in the same function?
7. What is unpacking?
8. How do you unpack a list?
9. How do you unpack a dictionary?
10. What is the use of kwargs in pipeline configuration?

## Revision Challenge

Create a function that accepts:
- A pipeline name as a required argument.
- Any number of positional table names.
- Any number of keyword configuration options.

Example:

```python
configure(
    "Sales_Pipeline",
    "Customers",
    "Orders",
    batch_size=1000,
    load_type="incremental"
)
```

Expected output:

```text
Pipeline: Sales_Pipeline
Tables: ('Customers', 'Orders')
Options: {'batch_size': 1000, 'load_type': 'incremental'}
```

Solution:

```python
def configure(pipeline_name, *tables, **options):
    print("Pipeline:", pipeline_name)
    print("Tables:", tables)
    print("Options:", options)

configure(
    "Sales_Pipeline",
    "Customers",
    "Orders",
    batch_size=1000,
    load_type="incremental"
)
```
