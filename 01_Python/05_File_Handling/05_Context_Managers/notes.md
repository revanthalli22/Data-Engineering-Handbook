# Python File Handling – Context Managers

## 1. What Is a Context Manager?

A context manager manages resources by setting them up and cleaning them up automatically.

Examples of resources:
- Files.
- Database connections.
- Network connections.
- Locks.

In file handling, context managers help ensure that files are closed after use.

## 2. The with Statement

Python uses the `with` statement to work with context managers.

Example:

```python
with open("sample.txt", "r", encoding="utf-8") as file:
    content = file.read()

print(content)
```

After leaving the `with` block, the file is automatically closed.

## 3. Why Use with?

Without a context manager:

```python
file = open("sample.txt", "r", encoding="utf-8")

content = file.read()

file.close()
```

If an exception occurs before `close()`, the file may remain open until cleanup occurs.

With a context manager:

```python
with open("sample.txt", "r", encoding="utf-8") as file:
    content = file.read()
```

The context manager closes the file when the block exits, including when an exception occurs.

## 4. Checking Whether a File Is Closed

```python
with open("sample.txt", "r", encoding="utf-8") as file:
    print(file.closed)

print(file.closed)
```

Output:

```text
False
True
```

## 5. Reading a File With with

```python
with open("sample.txt", "r", encoding="utf-8") as file:
    for line in file:
        print(line.strip())
```

## 6. Writing a File With with

```python
with open("sample.txt", "w", encoding="utf-8") as file:
    file.write("Python File Handling")
```

## 7. Reading and Writing CSV With with

```python
import csv

with open("employees.csv", "r", newline="", encoding="utf-8") as file:
    reader = csv.DictReader(file)

    for row in reader:
        print(row)
```

The `with` statement manages the file resource. The CSV module manages the CSV format.

## 8. Reading and Writing JSON With with

```python
import json

with open("employee.json", "r", encoding="utf-8") as file:
    data = json.load(file)
```

## 9. Multiple Context Managers

You can use multiple context managers in one `with` statement.

```python
with open("source.txt", "r", encoding="utf-8") as source, \
     open("target.txt", "w", encoding="utf-8") as target:

    target.write(source.read())
```

Both files are closed automatically when the block exits.

## 10. The Context Manager Protocol

A context manager implements two special methods:

- `__enter__()`: Runs when entering the `with` block.
- `__exit__()`: Runs when leaving the `with` block.

Example:

```python
class Demo:

    def __enter__(self):
        print("Entering")
        return self

    def __exit__(self, exc_type, exc_value, traceback):
        print("Exiting")

with Demo():
    print("Inside block")
```

Output:

```text
Entering
Inside block
Exiting
```

The `__exit__()` method also receives exception information if an exception occurs.

## 11. Creating a Custom Context Manager

```python
class FileManager:

    def __init__(self, filename, mode):
        self.filename = filename
        self.mode = mode

    def __enter__(self):
        self.file = open(self.filename, self.mode, encoding="utf-8")
        return self.file

    def __exit__(self, exc_type, exc_value, traceback):
        self.file.close()
```

Usage:

```python
with FileManager("sample.txt", "w") as file:
    file.write("Hello")
```

For normal file operations, built-in `open()` already provides a context manager, so a custom manager is not necessary.

## 12. contextlib.contextmanager

Python also allows a generator-based context manager using `contextlib.contextmanager`.

```python
from contextlib import contextmanager

@contextmanager
def managed_resource():
    print("Setup")

    try:
        yield
    finally:
        print("Cleanup")

with managed_resource():
    print("Working")
```

Output:

```text
Setup
Working
Cleanup
```

The code before `yield` is setup; the code in `finally` performs cleanup.

## 13. Data Engineering Example – Safe File Processing

```python
with open("pipeline.log", "a", encoding="utf-8") as file:
    file.write("Pipeline completed successfully\n")
```

The file is closed automatically even if the processing block exits due to an exception.

## 14. Common Mistakes

1. Forgetting indentation inside the `with` block.
2. Trying to use a file after the context has ended.
3. Assuming `with` handles every application error automatically.
4. Confusing the context manager with the file object.
5. Forgetting to handle file-not-found or permission errors.
6. Manually closing a file that is already managed by `with` unnecessarily.

## 15. Interview Questions and Answers

### Q1. What is a context manager?

An object that manages setup and cleanup of resources.

### Q2. What is the with statement?

A statement that uses a context manager to manage a block of code.

### Q3. Why use with when opening files?

It ensures the file is closed automatically when the block exits.

### Q4. What is __enter__()?

The special method executed when entering a context manager.

### Q5. What is __exit__()?

The special method executed when leaving a context manager.

### Q6. Does a context manager close a file if an exception occurs?

Yes, the file context manager performs cleanup when the block exits, including because of an exception.

### Q7. What is contextlib?

A standard Python module that provides utilities for creating and working with context managers.

### Q8. What is @contextmanager?

A decorator that converts a generator function into a context manager.

### Q9. Can we open two files in one with statement?

Yes. Multiple context managers can be used in one `with` statement.

### Q10. What is the advantage of a custom context manager?

It allows reusable resource setup and cleanup logic.

### Q11. Is open() a context manager?

The file object returned by `open()` supports the context manager protocol.

### Q12. How is this useful in Data Engineering?

It ensures files and other resources are cleaned up properly during ETL processing.

## Quick Revision

- Context manager = Resource setup and cleanup.
- `with` = Use a context manager.
- `__enter__()` = Enter the block.
- `__exit__()` = Exit and clean up.
- `contextlib` = Utilities for context managers.
- `@contextmanager` = Generator-based context manager.
