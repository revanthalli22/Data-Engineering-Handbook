# Built-in Python Modules

## 1. What is a module?

A **module** is a Python file containing reusable code such as functions, variables, and classes.

Instead of writing the same functionality repeatedly, we can import an existing module and use its features.

Example:

```python
import math

print(math.sqrt(25))
```

Output:
```text
5.0
```

Here:
- `math` is a built-in Python module.
- `import` loads the module.
- `sqrt()` is a function provided by the module.

## 2. What are built-in modules?

Python provides many modules as part of its standard library. They are available with a normal Python installation.

Common modules:

| Module | Purpose |
|---|---|
| `math` | Mathematical operations |
| `random` | Random values |
| `datetime` | Dates and times |
| `os` | Operating-system operations |
| `sys` | Python interpreter information |
| `json` | JSON data processing |
| `csv` | CSV file processing |
| `statistics` | Statistical calculations |
| `collections` | Specialized data structures |
| `pathlib` | File and directory paths |

## 3. Importing a module

### Import the complete module

```python
import math

print(math.pi)
print(math.sqrt(36))
```

Output:
```text
3.141592653589793
6.0
```

Use the module name followed by a dot to access its members.

### Import a specific function

```python
from math import sqrt

print(sqrt(49))
```

Output:
```text
7.0
```

### Import multiple functions

```python
from math import sqrt, pow

print(sqrt(64))
print(pow(2, 3))
```

Output:
```text
8.0
8.0
```

### Use an alias

```python
import datetime as dt

print(dt.date.today())
```

`dt` is an alias for the `datetime` module.

## 4. The math module

Useful functions:

| Function | Purpose |
|---|---|
| `math.sqrt(x)` | Square root |
| `math.ceil(x)` | Round upward |
| `math.floor(x)` | Round downward |
| `math.factorial(x)` | Factorial |
| `math.pow(x, y)` | Power |
| `math.pi` | Value of pi |

Example:

```python
import math

print(math.ceil(10.2))
print(math.floor(10.8))
print(math.factorial(5))
```

Output:
```text
11
10
120
```

## 5. The random module

Used to generate random values.

```python
import random

print(random.randint(1, 10))
```

The output is a random integer between 1 and 10, inclusive.

Other useful functions:

- `random.random()` – random float between 0 and 1.
- `random.choice(items)` – selects one item.
- `random.shuffle(items)` – shuffles a list in place.
- `random.sample(items, k)` – selects `k` unique items.

Randomness is useful for testing and sample-data generation, not for secure passwords or security tokens.

## 6. The datetime module

Used to work with dates and times.

```python
from datetime import date, datetime, timedelta

today = date.today()
now = datetime.now()

print(today)
print(now)
```

Add days:

```python
from datetime import date, timedelta

today = date.today()
tomorrow = today + timedelta(days=1)

print(tomorrow)
```

Format a date:

```python
from datetime import datetime

current_time = datetime.now()

print(current_time.strftime("%Y-%m-%d"))
```

Common format codes:

| Code | Meaning |
|---|---|
| `%Y` | Four-digit year |
| `%m` | Month |
| `%d` | Day |
| `%H` | Hour (24-hour clock) |
| `%M` | Minute |
| `%S` | Second |

Convert text to a date:

```python
from datetime import datetime

date_text = "2026-12-03"
parsed_date = datetime.strptime(date_text, "%Y-%m-%d")

print(parsed_date)
```

## 7. The os module

Used to interact with the operating system.

```python
import os

print(os.getcwd())
```

Useful functions:

- `os.getcwd()` – current working directory.
- `os.listdir(path)` – list directory contents.
- `os.mkdir(path)` – create a directory.
- `os.makedirs(path, exist_ok=True)` – create nested directories.
- `os.path.exists(path)` – check whether a path exists.
- `os.path.join(a, b)` – combine path parts.

For modern path handling, prefer `pathlib` when appropriate.

## 8. The sys module

Provides information and operations related to the Python interpreter.

```python
import sys

print(sys.version)
print(sys.platform)
```

Useful attributes:

- `sys.version` – Python version.
- `sys.platform` – platform identifier.
- `sys.argv` – command-line arguments.
- `sys.path` – module search paths.

## 9. The json module

JSON is commonly used by APIs and data pipelines.

```python
import json

data = {
    "customer_id": 101,
    "name": "Ravi",
    "city": "Chennai"
}

json_text = json.dumps(data)

print(json_text)
```

Output:
```text
{"customer_id": 101, "name": "Ravi", "city": "Chennai"}
```

Important functions:

| Function | Purpose |
|---|---|
| `json.dumps()` | Python object → JSON string |
| `json.loads()` | JSON string → Python object |
| `json.dump()` | Write Python object to JSON file |
| `json.load()` | Read JSON file into Python object |

Remember:
- `dump` and `load` work with file objects.
- `dumps` and `loads` work with strings.

## 10. The collections module

Provides specialized containers.

### Counter

```python
from collections import Counter

statuses = ["SUCCESS", "FAILED", "SUCCESS", "SUCCESS", "FAILED"]

counts = Counter(statuses)

print(counts)
```

Output:
```text
Counter({'SUCCESS': 3, 'FAILED': 2})
```

### defaultdict

Provides a default value for missing keys.

```python
from collections import defaultdict

records = defaultdict(list)

records["Sales"].append(100)
records["Sales"].append(200)

print(records["Sales"])
print(records["Inventory"])
```

Output:
```text
[100, 200]
[]
```

### deque

A double-ended queue.

```python
from collections import deque

queue = deque([1, 2, 3])

queue.append(4)
queue.appendleft(0)

print(queue)
```

Output:
```text
deque([0, 1, 2, 3, 4])
```

## 11. The pathlib module

Provides an object-oriented approach to working with paths.

```python
from pathlib import Path

file_path = Path("data") / "customers.csv"

print(file_path)
print(file_path.suffix)
print(file_path.name)
```

Output:
```text
data/customers.csv
.csv
customers.csv
```

Check a file:

```python
from pathlib import Path

file_path = Path("customers.csv")

if file_path.exists():
    print("File exists")
else:
    print("File not found")
```

## 12. Data Engineering applications

| Requirement | Useful module |
|---|---|
| Generate load timestamp | `datetime` |
| Read API JSON | `json` |
| Count pipeline statuses | `collections.Counter` |
| Check source file | `pathlib` or `os` |
| Read command-line parameters | `sys` |
| Generate sample records | `random` |
| Calculate numeric values | `math` |

## 13. Important interview questions

**1. What is a Python module?**

A module is a Python file containing reusable code such as functions, classes, and variables.

**2. What is the difference between a module and a package?**

A module is a single Python file. A package organizes related modules into a directory structure.

**3. What is the difference between `import math` and `from math import sqrt`?**

The first imports the module and requires `math.sqrt()`. The second imports the function directly and allows `sqrt()`.

**4. What is an alias?**

An alternative name assigned during import, such as `import pandas as pd`.

**5. What is the difference between `json.load()` and `json.loads()`?**

`load()` reads JSON from a file object. `loads()` parses a JSON string.

**6. Why use `datetime` in data pipelines?**

To create timestamps, parse source dates, calculate date ranges, and track processing times.

**7. What is `Counter` used for?**

It counts occurrences of values in an iterable.

**8. Why use `pathlib`?**

It provides a convenient, object-oriented way to build and inspect file paths across operating systems.

**9. What is `sys.path`?**

It is the list of locations Python searches when importing modules.

**10. Are built-in modules the same as third-party libraries?**

No. Built-in standard-library modules come with Python. Third-party libraries are installed separately, usually using pip.
