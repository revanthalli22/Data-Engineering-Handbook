# Python *args and **kwargs

## 1. Why Do We Need args and kwargs?

Sometimes we do not know in advance how many arguments a function will receive.

Python provides:

- `*args` for a variable number of positional arguments.
- `**kwargs` for a variable number of keyword arguments.

## 2. What Is *args?

`*args` collects extra positional arguments into a tuple.

Syntax:

```python
def function_name(*args):
    statements
```

Example:

```python
def add_numbers(*args):
    print(args)

add_numbers(10, 20, 30)
```

Output:

```text
(10, 20, 30)
```

The name `args` is a convention. The `*` is what matters.

## 3. Using *args in Calculations

```python
def add_numbers(*args):
    return sum(args)

print(add_numbers(10, 20, 30))
```

Output:

```text
60
```

## 4. Iterating Through args

```python
def display(*args):
    for value in args:
        print(value)

display("Python", "SQL", "PySpark")
```

## 5. Normal Parameters With *args

```python
def employee(name, *skills):
    print("Name:", name)
    print("Skills:", skills)

employee("Revanth", "Python", "SQL", "PySpark")
```

Output:

```text
Name: Revanth
Skills: ('Python', 'SQL', 'PySpark')
```

## 6. What Is **kwargs?

`**kwargs` collects extra keyword arguments into a dictionary.

Syntax:

```python
def function_name(**kwargs):
    statements
```

Example:

```python
def employee(**kwargs):
    print(kwargs)

employee(name="Revanth", role="Data Engineer")
```

Output:

```text
{'name': 'Revanth', 'role': 'Data Engineer'}
```

## 7. Accessing kwargs

```python
def employee(**kwargs):
    print(kwargs["name"])
    print(kwargs["role"])

employee(name="Revanth", role="Data Engineer")
```

## 8. Iterating Through kwargs

```python
def display(**kwargs):
    for key, value in kwargs.items():
        print(key, value)

display(name="Rahul", city="Chennai")
```

## 9. Using Both *args and **kwargs

```python
def process(*args, **kwargs):
    print(args)
    print(kwargs)

process(10, 20, name="Revanth", role="Engineer")
```

Output:

```text
(10, 20)
{'name': 'Revanth', 'role': 'Engineer'}
```

## 10. Function Parameter Order

When combining these forms, the typical order is:

```python
def example(required, default=10, *args, **kwargs):
    pass
```

Keyword-only parameters can also be used:

```python
def example(name, *, role):
    print(name, role)

example("Revanth", role="Data Engineer")
```

## 11. Unpacking With * and **

The same operators can unpack values when calling a function.

### Unpacking a list or tuple

```python
def add(a, b, c):
    return a + b + c

numbers = [10, 20, 30]

print(add(*numbers))
```

### Unpacking a dictionary

```python
def employee(name, role):
    print(name, role)

data = {"name": "Revanth", "role": "Data Engineer"}

employee(**data)
```

## 12. Data Engineering Example

A flexible pipeline configuration:

```python
def configure_pipeline(source, target, **options):
    print("Source:", source)
    print("Target:", target)
    print("Options:", options)

configure_pipeline(
    "PostgreSQL",
    "Azure SQL",
    batch_size=1000,
    load_type="incremental",
    retry_count=3
)
```

## 13. args vs kwargs

| Feature | *args | **kwargs |
|---|---|---|
| Purpose | Extra positional arguments | Extra keyword arguments |
| Data type | Tuple | Dictionary |
| Access | Index or iteration | Key or iteration |
| Example | `func(10, 20)` | `func(name="A")` |

## 14. Common Mistakes

- Using `*args` when the function expects keyword arguments.
- Using `**kwargs` with positional values.
- Forgetting that `args` is a tuple.
- Forgetting that `kwargs` is a dictionary.
- Incorrect parameter order.
- Passing duplicate values to the same parameter.

## 15. Interview Questions

1. What is *args?
2. What is **kwargs?
3. What is the difference between them?
4. What data type does args create?
5. What data type does kwargs create?
6. Can both be used in one function?
7. What is argument unpacking?
8. How do you unpack a dictionary?
9. Can we use another name instead of args?
10. Give a Data Engineering use case for kwargs.
