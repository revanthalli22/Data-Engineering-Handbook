# Python Function Arguments

## 1. What Are Function Arguments?

Arguments are values passed to a function when it is called.

Parameters are the variables that receive those values.

```python
def greet(name):
    print("Hello", name)

greet("Revanth")
```

- `name` is the parameter.
- `"Revanth"` is the argument.

## 2. Types of Function Arguments

Python supports several ways of passing arguments:

1. Positional arguments.
2. Keyword arguments.
3. Default arguments.
4. Variable-length positional arguments (`*args`).
5. Variable-length keyword arguments (`**kwargs`).

The last two will be covered in Topic 06.

## 3. Positional Arguments

Values are assigned based on their position.

```python
def employee(name, role):
    print(name)
    print(role)

employee("Revanth", "Data Engineer")
```

Output:

```text
Revanth
Data Engineer
```

Changing the order changes which parameter receives each value.

## 4. Keyword Arguments

Values are assigned using parameter names.

```python
def employee(name, role):
    print(name)
    print(role)

employee(role="Data Engineer", name="Revanth")
```

Output:

```text
Revanth
Data Engineer
```

Keyword arguments improve readability.

## 5. Default Arguments

A default value is used when the caller does not provide that argument.

```python
def greet(name="Guest"):
    print("Hello", name)

greet()
greet("Revanth")
```

Output:

```text
Hello Guest
Hello Revanth
```

## 6. Multiple Default Arguments

```python
def employee(name, role="Data Engineer", location="Chennai"):
    print(name, role, location)

employee("Revanth")
```

Output:

```text
Revanth Data Engineer Chennai
```

## 7. Required and Optional Parameters

```python
def calculate_salary(name, salary, bonus=5000):
    total = salary + bonus
    print(name, total)

calculate_salary("Rahul", 30000)
```

Output:

```text
Rahul 35000
```

Here:
- `name` and `salary` are required.
- `bonus` is optional.

## 8. Positional and Keyword Arguments Together

Positional arguments must come before keyword arguments in a function call.

Correct:

```python
def employee(name, role, city):
    print(name, role, city)

employee("Revanth", role="Data Engineer", city="Chennai")
```

Incorrect:

```python
employee(name="Revanth", "Data Engineer", "Chennai")
```

## 9. Argument Order in Function Definitions

Required parameters should appear before parameters with default values.

Correct:

```python
def calculate(amount, tax=10):
    return amount + tax
```

Incorrect:

```python
def calculate(tax=10, amount):
    return amount + tax
```

## 10. Mutable Default Argument Warning

Avoid using mutable objects such as lists as default arguments.

Problematic:

```python
def add_record(record, records=[]):
    records.append(record)
    return records
```

The same list may be reused between calls.

Safer:

```python
def add_record(record, records=None):
    if records is None:
        records = []

    records.append(record)
    return records
```

## 11. Data Engineering Example

```python
def load_data(source, target, mode="incremental"):
    print("Source:", source)
    print("Target:", target)
    print("Load Mode:", mode)

load_data("PostgreSQL", "Azure SQL")
```

Output:

```text
Source: PostgreSQL
Target: Azure SQL
Load Mode: incremental
```

## 12. Interview Questions

1. What is an argument?
2. What is the difference between a parameter and an argument?
3. What are positional arguments?
4. What are keyword arguments?
5. What are default arguments?
6. Can we change the order of keyword arguments?
7. Can positional arguments follow keyword arguments in a call?
8. What is a required parameter?
9. What is an optional parameter?
10. Why should mutable default arguments be avoided?
11. What happens when a required argument is missing?
12. What happens when an unexpected keyword argument is passed?

## Quick Revision

| Type | Meaning |
|---|---|
| Positional | Assigned by position |
| Keyword | Assigned by parameter name |
| Default | Uses a predefined value when omitted |
| Required | Must be supplied by caller |
| Optional | Can be omitted if it has a default |
| `*args` | Accepts extra positional arguments |
| `**kwargs` | Accepts extra keyword arguments |
