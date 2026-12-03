# Packages and Imports – Practice Solutions

## Q1. What is the difference between a module and a package?

**Answer:**

- Module: a Python file containing reusable code.
- Package: a directory that organizes related modules.

## Q2. Create a module named `calculator.py` with an addition function.

File: `calculator.py`

```python
def add(a, b):
    return a + b
```

File: `main.py`

```python
import calculator

print(calculator.add(10, 20))
```

Output:
```text
30
```

## Q3. Import only the `add` function from a module.

```python
from calculator import add

print(add(5, 7))
```

Output:
```text
12
```

## Q4. Import a module using an alias.

```python
import calculator as calc

print(calc.add(3, 4))
```

Output:
```text
7
```

## Q5. Create a package with two modules.

Folder structure:

```text
project/
    main.py
    utilities/
        __init__.py
        calculations.py
        text_utils.py
```

`calculations.py`:

```python
def multiply(a, b):
    return a * b
```

`text_utils.py`:

```python
def uppercase(value):
    return value.upper()
```

`main.py`:

```python
from utilities.calculations import multiply
from utilities.text_utils import uppercase

print(multiply(5, 4))
print(uppercase("python"))
```

Output:
```text
20
PYTHON
```

## Q6. What is the purpose of `__init__.py`?

**Answer:** It initializes a regular Python package and can expose selected functions or classes for convenient imports.

## Q7. Write an absolute import.

```python
from utilities.calculations import multiply

print(multiply(3, 5))
```

Output:
```text
15
```

## Q8. Write a relative import inside a package.

Inside `utilities/report.py`:

```python
from .calculations import multiply

def calculate():
    return multiply(4, 5)
```

When imported as part of the package:

```python
from utilities.report import calculate

print(calculate())
```

Output:
```text
20
```

## Q9. What does `from math import *` mean?

**Answer:** It imports names from the math module into the current namespace. Explicit imports are generally preferable because they make dependencies clearer.

## Q10. What is ModuleNotFoundError?

**Answer:** It occurs when Python cannot find the module or package requested in an import statement.

## Q11. Create a reusable customer validation function.

```python
def validate_customer(record):
    required = ["customer_id", "name"]

    return all(
        field in record and record[field] is not None
        for field in required
    )

print(validate_customer({
    "customer_id": 101,
    "name": "Ravi"
}))
```

Output:
```text
True
```

## Q12. Create a transformation function in a separate module.

`transformations.py`:

```python
def uppercase_name(name):
    return name.strip().upper()
```

`main.py`:

```python
from transformations import uppercase_name

print(uppercase_name(" ravi "))
```

Output:
```text
RAVI
```

## Q13. What is a subpackage?

**Answer:** A package inside another package.

Example:

```text
etl/
    __init__.py
    ingestion/
        __init__.py
        reader.py
    validation/
        __init__.py
        checks.py
```

## Q14. Why should we avoid circular imports?

**Answer:** Circular imports can cause partially initialized modules and import errors. Shared functionality should be moved into a separate module where possible.

## Q15. Design a simple ETL package structure.

**Answer:**

```text
customer_etl/
    main.py
    ingestion/
        __init__.py
        reader.py
    transformation/
        __init__.py
        transform.py
    validation/
        __init__.py
        checks.py
    config/
        __init__.py
        settings.py
```

Each package has a separate responsibility: reading data, transforming data, validating data, and storing configuration.
