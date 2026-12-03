# Python Return Statement

## 1. What Is return?

The `return` statement sends a result from a function back to the code that called it.

```python
def add(a, b):
    return a + b

result = add(10, 20)

print(result)
```

Output:

```text
30
```

## 2. Difference Between print and return

`print()` displays information on the screen.

`return` sends a value back to the caller.

Example using print:

```python
def add(a, b):
    print(a + b)

result = add(10, 20)

print(result)
```

Output:

```text
30
None
```

Why is the second output `None`?

Because the function displayed the result but did not return a value.

Example using return:

```python
def add(a, b):
    return a + b

result = add(10, 20)

print(result)
```

Output:

```text
30
```

## 3. Function Without Explicit Return

If a function reaches its end without a return statement, Python returns `None`.

```python
def greet():
    print("Hello")

result = greet()

print(result)
```

Output:

```text
Hello
None
```

## 4. Returning Different Data Types

A function can return:

- Integer.
- Float.
- String.
- Boolean.
- List.
- Tuple.
- Dictionary.
- Other objects.

Example:

```python
def get_employee():
    return {
        "id": 101,
        "name": "Rahul"
    }

print(get_employee())
```

## 5. Returning Multiple Values

Python allows a function to return multiple values, which are packaged into a tuple.

```python
def calculate(a, b):
    return a + b, a - b

addition, subtraction = calculate(20, 10)

print(addition)
print(subtraction)
```

Output:

```text
30
10
```

## 6. Returning a List

```python
def get_sales():
    return [1000, 2000, 3000]

sales = get_sales()

print(sales)
```

## 7. Returning a Dictionary

```python
def get_customer():
    return {
        "customer_id": 101,
        "customer_name": "Rahul"
    }

customer = get_customer()

print(customer["customer_name"])
```

Output:

```text
Rahul
```

## 8. Early Return

A function can return early when a condition is met.

```python
def validate_age(age):
    if age < 18:
        return "Invalid"

    return "Valid"

print(validate_age(15))
```

Output:

```text
Invalid
```

Once Python executes `return`, that function call ends immediately.

## 9. Returning from Conditional Statements

```python
def check_number(number):
    if number > 0:
        return "Positive"
    elif number < 0:
        return "Negative"
    else:
        return "Zero"

print(check_number(-5))
```

Output:

```text
Negative
```

## 10. Data Engineering Example

```python
def process_transaction(transaction):
    if transaction["amount"] <= 0:
        return "Invalid Transaction"

    return "Valid Transaction"

record = {"amount": 500}

print(process_transaction(record))
```

Output:

```text
Valid Transaction
```

## 11. Returning Data Quality Results

```python
def validate_record(record):
    errors = []

    if not record.get("id"):
        errors.append("Missing ID")

    if not record.get("name"):
        errors.append("Missing Name")

    return errors

record = {"id": 101}

print(validate_record(record))
```

Output:

```text
['Missing Name']
```

## 12. Important Rules

- `return` ends the current function call.
- Code after an executed return in the same execution path is not executed.
- A function may return one value or multiple values.
- Multiple returned values are packaged into a tuple.
- Without an explicit return, Python returns `None`.
- A returned value can be stored in a variable or passed to another function.

## 13. Interview Questions

1. What is the purpose of return?
2. What is the difference between print and return?
3. What does a function return by default?
4. Can a function return multiple values?
5. How does Python handle multiple return values?
6. Can a function return a dictionary?
7. What is an early return?
8. Does return terminate function execution?
9. Can we return None explicitly?
10. Why is return useful in ETL development?
