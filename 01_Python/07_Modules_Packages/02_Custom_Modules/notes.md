# Custom Python Modules

## 1. What is a custom module?

A custom module is a Python file created by a developer to organize reusable code.

For example, suppose you repeatedly calculate record counts, validate customer records, and format timestamps in multiple programs.

Instead of writing these functions in every file, create a reusable module.

Example project:

```text
project/
    main.py
    data_utils.py
```

`data_utils.py`:

```python
def calculate_total(values):
    return sum(values)
```

`main.py`:

```python
import data_utils

result = data_utils.calculate_total([100, 200, 300])

print(result)
```

Output:
```text
600
```

## 2. How Python imports custom modules

When you execute:

```python
import data_utils
```

Python searches for a module named `data_utils` using its module search path.

The current script directory is normally included in the search path. Python also searches standard library and installed package locations.

The file should generally be named `data_utils.py`.

Do not include the `.py` extension in the import statement.

Correct:

```python
import data_utils
```

Incorrect:

```python
import data_utils.py
```

## 3. Import a custom module

Assume the following file exists.

`calculator.py`:

```python
def add(a, b):
    return a + b

def subtract(a, b):
    return a - b
```

Another file can import it:

```python
import calculator

print(calculator.add(10, 5))
print(calculator.subtract(10, 5))
```

Output:
```text
15
5
```

## 4. Import selected functions

```python
from calculator import add

print(add(20, 10))
```

Output:
```text
30
```

## 5. Import with an alias

```python
import calculator as calc

print(calc.add(5, 3))
```

Output:
```text
8
```

## 6. Create a reusable Data Engineering module

Example structure:

```text
etl_project/
    main.py
    etl_utils.py
```

`etl_utils.py`:

```python
def validate_record(record):
    required_fields = ["customer_id", "name"]

    for field in required_fields:
        if field not in record or record[field] is None:
            return False

    return True


def count_records(records):
    return len(records)
```

`main.py`:

```python
import etl_utils

records = [
    {"customer_id": 101, "name": "Ravi"},
    {"customer_id": 102, "name": "Priya"}
]

print(etl_utils.count_records(records))
```

Output:
```text
2
```

## 7. The `__name__` variable

Every Python module has a special variable called `__name__`.

When a Python file is executed directly, its `__name__` is set to:

```python
"__main__"
```

When imported by another module, its `__name__` is usually the module's import name.

Example:

```python
def greet():
    print("Hello")

if __name__ == "__main__":
    greet()
```

This means `greet()` runs when the file is executed directly, but not merely because it is imported.

This pattern is called the main guard.

## 8. Why use the main guard?

Without a main guard, top-level statements execute during import.

This can cause unwanted behavior, such as:
- Running an ETL pipeline just because a utility module was imported.
- Printing unnecessary output.
- Creating files during import.
- Connecting to databases unexpectedly.

Use the main guard to separate reusable definitions from execution logic.

## 9. Module-level variables

A module can contain variables.

`config.py`:

```python
SOURCE_NAME = "CUSTOMER_API"
BATCH_SIZE = 1000
```

Usage:

```python
import config

print(config.SOURCE_NAME)
print(config.BATCH_SIZE)
```

Output:
```text
CUSTOMER_API
1000
```

For larger projects, configuration often belongs in dedicated configuration files or environment variables rather than hardcoded Python constants.

## 10. Avoid circular imports

A circular import occurs when two modules depend on each other in a way that creates an import cycle.

Example:

- `module_a.py` imports `module_b.py`.
- `module_b.py` imports `module_a.py`.

This can lead to partially initialized modules and import errors.

Better design:
- Keep dependencies flowing in one direction.
- Move shared functions into a third module.
- Avoid unnecessary cross-imports.

## 11. Custom module naming conventions

Prefer:
- Lowercase names.
- Underscores between words.
- Clear names based on purpose.

Examples:

```text
file_utils.py
date_utils.py
validation_utils.py
etl_config.py
```

Avoid vague names such as:

```text
abc.py
test1.py
new.py
```

Also avoid naming your own files after standard-library modules such as `json.py`, `random.py`, or `datetime.py`. These names can shadow the standard modules.

## 12. Data Engineering applications

Reusable modules can contain:

- Source file validation.
- Date and timestamp formatting.
- API response validation.
- Record-count calculations.
- Logging setup.
- Data transformation functions.
- Configuration loading.

A good project separates business logic, configuration, and execution code.

## 13. Interview questions

**1. What is a custom module?**

A Python file created by a developer to store reusable code.

**2. How do you import a custom module?**

Use `import module_name` or `from module_name import function_name`.

**3. What is `__name__ == "__main__"`?**

It checks whether the file is being executed directly rather than imported as a module.

**4. Why use reusable modules?**

They reduce duplicate code, improve maintainability, and make testing easier.

**5. Can a module contain variables and classes?**

Yes. A module can contain functions, classes, variables, and executable statements.

**6. What is a circular import?**

A dependency cycle in which modules import each other.

**7. What is module search path?**

The locations Python checks when searching for an imported module.

**8. Why should we avoid naming a custom file `json.py`?**

It can shadow Python's standard `json` module and cause unexpected import behavior.

**9. Does importing a module execute its top-level code?**

Yes. Top-level statements execute when the module is first imported.

**10. How can we prevent a script from executing when imported?**

Put execution code inside a function and call it under the `if __name__ == "__main__":` guard.
