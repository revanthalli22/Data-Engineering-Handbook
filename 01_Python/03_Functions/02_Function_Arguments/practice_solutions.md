# Function Arguments – Practice Solutions

## Beginner Questions

### 1. Create a function with two positional arguments.

```python
def add(a, b):
    print(a + b)

add(10, 20)
```

Output:

```text
30
```

### 2. Create a function using keyword arguments.

```python
def employee(name, role):
    print(name, role)

employee(role="Data Engineer", name="Revanth")
```

Output:

```text
Revanth Data Engineer
```

### 3. Create a function with a default argument.

```python
def greet(name="Guest"):
    print("Hello", name)

greet()
```

Output:

```text
Hello Guest
```

### 4. Override the default value.

```python
def greet(name="Guest"):
    print("Hello", name)

greet("Revanth")
```

Output:

```text
Hello Revanth
```

### 5. Calculate salary with a default bonus.

```python
def salary(amount, bonus=5000):
    return amount + bonus

print(salary(30000))
```

Output:

```text
35000
```

### 6. Calculate salary with a custom bonus.

```python
def salary(amount, bonus=5000):
    return amount + bonus

print(salary(30000, 10000))
```

Output:

```text
40000
```

### 7. Create a function with three arguments.

```python
def employee(name, role, city):
    print(name, role, city)

employee("Revanth", "Data Engineer", "Chennai")
```

Output:

```text
Revanth Data Engineer Chennai
```

### 8. Use keyword arguments in a different order.

```python
def order(order_id, amount, status):
    print(order_id, amount, status)

order(status="SUCCESS", amount=1000, order_id="O101")
```

Output:

```text
O101 1000 SUCCESS
```

## Intermediate Questions

### 9. Calculate tax using a default tax rate.

```python
def calculate_tax(amount, rate=10):
    return amount * rate / 100

print(calculate_tax(5000))
```

Output:

```text
500.0
```

### 10. Calculate tax with a custom rate.

```python
def calculate_tax(amount, rate=10):
    return amount * rate / 100

print(calculate_tax(5000, 18))
```

Output:

```text
900.0
```

### 11. Create a function with required and optional parameters.

```python
def create_employee(name, department="IT"):
    print(name, department)

create_employee("Rahul")
```

Output:

```text
Rahul IT
```

### 12. Create a database connection configuration function.

```python
def database_config(server, database, port=5432):
    print(server, database, port)

database_config("localhost", "SalesDB")
```

Output:

```text
localhost SalesDB 5432
```

### 13. Override the database port.

```python
def database_config(server, database, port=5432):
    print(server, database, port)

database_config("localhost", "SalesDB", 1433)
```

Output:

```text
localhost SalesDB 1433
```

### 14. Create a safe function using None as default.

```python
def add_value(value, values=None):
    if values is None:
        values = []

    values.append(value)
    return values

print(add_value(10))
print(add_value(20))
```

Output:

```text
[10]
[20]
```

## Data Engineering Questions

### 15. Create a function to configure an ETL load.

```python
def etl_config(source, target, load_type="incremental"):
    print("Source:", source)
    print("Target:", target)
    print("Load:", load_type)

etl_config("PostgreSQL", "Azure SQL")
```

Output:

```text
Source: PostgreSQL
Target: Azure SQL
Load: incremental
```

### 16. Create a function with configurable batch size.

```python
def process_batch(records, batch_size=1000):
    print("Records:", len(records))
    print("Batch size:", batch_size)

process_batch([1, 2, 3, 4, 5])
```

Output:

```text
Records: 5
Batch size: 1000
```

### 17. Validate required columns.

```python
def validate_columns(record, required=None):
    if required is None:
        required = ["id", "name"]

    for column in required:
        if column not in record:
            return "Missing " + column

    return "Valid"

data = {"id": 101, "name": "Rahul"}

print(validate_columns(data))
```

Output:

```text
Valid
```

### 18. Calculate transaction amount with configurable discount.

```python
def final_amount(amount, discount=0):
    return amount - (amount * discount / 100)

print(final_amount(1000, 10))
```

Output:

```text
900.0
```

## Interview Questions

1. Explain positional arguments.
2. Explain keyword arguments.
3. Explain default arguments.
4. What is the difference between required and optional parameters?
5. Can keyword arguments be passed in any order?
6. Why must positional arguments come before keyword arguments in a call?
7. Why are mutable default arguments dangerous?
8. What is the difference between `None` and an empty list?
9. What happens if a required parameter is missing?
10. Give an example of default arguments in an ETL pipeline.

## Revision Challenge

Create a function with:
- `source` as a required parameter.
- `target` as a required parameter.
- `load_type` defaulting to `"incremental"`.
- `batch_size` defaulting to `1000`.

Expected call:

```python
configure_pipeline("PostgreSQL", "Azure SQL")
```

Expected output:

```text
Source: PostgreSQL
Target: Azure SQL
Load Type: incremental
Batch Size: 1000
```

Solution:

```python
def configure_pipeline(source, target, load_type="incremental", batch_size=1000):
    print("Source:", source)
    print("Target:", target)
    print("Load Type:", load_type)
    print("Batch Size:", batch_size)

configure_pipeline("PostgreSQL", "Azure SQL")
```
