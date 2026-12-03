# Python Packages and Imports

## 1. What is a package?

A **package** is a way to organize related Python modules into directories.

A module is usually one `.py` file. A package groups multiple modules together.

Example:

```text
data_project/
    main.py
    utilities/
        __init__.py
        date_utils.py
        file_utils.py
        validation_utils.py
```

Here:
- `utilities` is a package.
- `date_utils.py` is a module.
- `file_utils.py` is a module.
- `validation_utils.py` is a module.
- `__init__.py` traditionally marks a regular Python package and can also initialize its namespace.

## 2. Why use packages?

Packages help us:
- Organize large projects.
- Separate responsibilities.
- Reuse code.
- Avoid putting everything in one Python file.
- Maintain and test code more easily.

A Data Engineering project might have separate packages for ingestion, transformation, validation, and logging.

## 3. Create a package

Example:

```text
etl_project/
    main.py
    etl_utils/
        __init__.py
        validation.py
        transformation.py
```

`validation.py`:

```python
def is_valid_id(customer_id):
    return customer_id is not None
```

`transformation.py`:

```python
def uppercase_name(name):
    return name.upper()
```

## 4. Import a module from a package

If `main.py` is in the `etl_project` directory:

```python
from etl_utils import validation

print(validation.is_valid_id(101))
```

Output:

```text
True
```

## 5. Import a function from a package module

```python
from etl_utils.validation import is_valid_id

print(is_valid_id(101))
```

Output:

```text
True
```

The import path is:

`package_name.module_name.function_name`

## 6. Import multiple modules

```python
from etl_utils import validation, transformation
```

Then use:

```python
validation.is_valid_id(101)
transformation.uppercase_name("ravi")
```

## 7. What is `__init__.py`?

`__init__.py` is a special file used to initialize a regular Python package.

It can:
- Be empty.
- Contain package initialization code.
- Expose selected functions for convenient imports.

Example structure:

```text
etl_utils/
    __init__.py
    validation.py
```

`validation.py`:

```python
def validate_id(value):
    return value is not None
```

`__init__.py`:

```python
from .validation import validate_id
```

Now this import can work:

```python
from etl_utils import validate_id

print(validate_id(101))
```

Output:

```text
True
```

Note: Modern Python also supports namespace packages without `__init__.py`. For beginner projects, using `__init__.py` makes the package structure explicit.

## 8. Absolute imports

An absolute import uses the full package path from an importable root.

```python
from etl_utils.validation import validate_id
```

This is usually easy to read and understand.

## 9. Relative imports

Relative imports refer to modules using dots.

Inside a package:

```python
from .validation import validate_id
```

Meaning:
- `.` refers to the current package.
- `..` refers to the parent package.

Relative imports are useful inside packages. They generally require the module to be imported as part of a package, not run directly as a standalone script.

## 10. Import aliases

```python
import etl_utils.validation as validation

print(validation.validate_id(101))
```

An alias gives an imported module a shorter name.

## 11. Wildcard imports

Example:

```python
from math import *
```

This imports many names from the module into the current namespace.

Avoid wildcard imports in production code because:
- It is unclear where names came from.
- Names can overwrite one another.
- Code becomes harder to maintain.

Prefer explicit imports:

```python
from math import sqrt, ceil
```

## 12. Package project structure for Data Engineering

A small ETL application could look like this:

```text
customer_etl/
    main.py
    config/
        __init__.py
        settings.py
    ingestion/
        __init__.py
        source_reader.py
    transformation/
        __init__.py
        customer_transform.py
    validation/
        __init__.py
        customer_checks.py
    logging_utils/
        __init__.py
        logger.py
```

Possible responsibilities:

| Package | Responsibility |
|---|---|
| `config` | Configuration values |
| `ingestion` | Read data from source systems |
| `transformation` | Transform source records |
| `validation` | Validate records and schemas |
| `logging_utils` | Set up application logging |
| `main.py` | Coordinate execution |

## 13. Common import errors

### ModuleNotFoundError

Python cannot locate the requested module or package.

Possible causes:
- Incorrect module name.
- Module is not installed.
- Wrong working directory or import path.
- Package is outside the accessible project structure.

### ImportError

Python found a module or package, but could not import the requested name.

Possible causes:
- Function or class does not exist.
- Incorrect import path.
- Circular import.
- Partially initialized module.

### Naming conflicts

Avoid creating files with names such as:
- `json.py`
- `random.py`
- `collections.py`
- `datetime.py`

These can shadow standard-library modules.

## 14. Interview questions

**1. What is a Python package?**

A directory structure that organizes related Python modules.

**2. What is the difference between a module and a package?**

A module is generally one Python file. A package organizes modules in a directory.

**3. What is `__init__.py`?**

A file used to initialize a regular Python package and optionally expose package-level names.

**4. What is an absolute import?**

An import that specifies the package path from an importable root.

**5. What is a relative import?**

An import that uses dots to refer to the current or parent package.

**6. What is a wildcard import?**

An import using `from module import *`. It is generally discouraged in production code.

**7. What causes ModuleNotFoundError?**

Python cannot find the requested module in its import search locations.

**8. Why organize ETL code into packages?**

It separates ingestion, transformation, validation, configuration, and logging, making the project easier to maintain and test.

**9. Can a package contain another package?**

Yes. This is called a subpackage.

**10. Can a Python package work without `__init__.py`?**

Yes, Python supports namespace packages. However, `__init__.py` is useful for explicit regular package organization.
