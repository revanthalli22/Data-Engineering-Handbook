# Context Managers – Practice Questions and Solutions

## Beginner Questions

### Q1. Read a file using with.

```python
with open("sample.txt", "r", encoding="utf-8") as file:
    content = file.read()

print(content)
```

If the file contains `Hello Python`:

```text
Hello Python
```

### Q2. Write content using with.

```python
with open("sample.txt", "w", encoding="utf-8") as file:
    file.write("Data Engineering")

print("Written")
```

Output:

```text
Written
```

### Q3. Check whether a file closes automatically.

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

### Q4. Append a pipeline log.

```python
with open("pipeline.log", "a", encoding="utf-8") as file:
    file.write("Pipeline completed\n")

print("Log added")
```

Output:

```text
Log added
```

### Q5. Read a file line by line.

```python
with open("sample.txt", "w", encoding="utf-8") as file:
    file.write("Python\nSQL\n")

with open("sample.txt", "r", encoding="utf-8") as file:
    for line in file:
        print(line.strip())
```

Output:

```text
Python
SQL
```

## Intermediate Questions

### Q6. Copy one file into another.

```python
with open("source.txt", "w", encoding="utf-8") as file:
    file.write("Python")

with open("source.txt", "r", encoding="utf-8") as source, \
     open("target.txt", "w", encoding="utf-8") as target:

    target.write(source.read())

print("Copied")
```

Output:

```text
Copied
```

### Q7. Handle missing files.

```python
try:
    with open("missing.txt", "r", encoding="utf-8") as file:
        print(file.read())
except FileNotFoundError:
    print("File not found")
```

Output:

```text
File not found
```

### Q8. Use two context managers together.

```python
with open("source.txt", "w", encoding="utf-8") as source:
    source.write("Hello")

with open("source.txt", "r", encoding="utf-8") as source, \
     open("target.txt", "w", encoding="utf-8") as target:

    target.write(source.read())

print("Completed")
```

Output:

```text
Completed
```

### Q9. Create a custom context manager.

```python
class Demo:

    def __enter__(self):
        print("Start")
        return self

    def __exit__(self, exc_type, exc_value, traceback):
        print("End")

with Demo():
    print("Working")
```

Output:

```text
Start
Working
End
```

### Q10. Create a generator-based context manager.

```python
from contextlib import contextmanager

@contextmanager
def demo():
    print("Start")

    try:
        yield
    finally:
        print("End")

with demo():
    print("Working")
```

Output:

```text
Start
Working
End
```

## Data Engineering Questions

### Q11. Read a CSV safely.

```python
import csv

with open("employees.csv", "r", newline="", encoding="utf-8") as file:
    reader = csv.DictReader(file)

    for row in reader:
        print(row)
```

Output depends on the CSV contents. For one record:

```text
{'id': '101', 'name': 'Rahul'}
```

### Q12. Read JSON safely.

```python
import json

with open("employee.json", "w", encoding="utf-8") as file:
    json.dump({"id": 101, "name": "Rahul"}, file)

with open("employee.json", "r", encoding="utf-8") as file:
    data = json.load(file)

print(data["name"])
```

Output:

```text
Rahul
```

### Q13. Count non-empty records.

```python
with open("sample.txt", "w", encoding="utf-8") as file:
    file.write("A\n\nB\nC\n")

with open("sample.txt", "r", encoding="utf-8") as file:
    count = sum(1 for line in file if line.strip())

print("Records:", count)
```

Output:

```text
Records: 3
```

### Q14. Convert file contents to uppercase.

```python
with open("source.txt", "w", encoding="utf-8") as file:
    file.write("python\ndata engineering")

with open("source.txt", "r", encoding="utf-8") as source, \
     open("target.txt", "w", encoding="utf-8") as target:

    for line in source:
        target.write(line.upper())

with open("target.txt", "r", encoding="utf-8") as file:
    print(file.read())
```

Output:

```text
PYTHON
DATA ENGINEERING
```

## Interview Questions and Answers

1. **What is a context manager?**  
   A mechanism for managing resource setup and cleanup.

2. **What is the with statement?**  
   It executes a block using a context manager.

3. **Why use with for files?**  
   It ensures the file is closed when the block exits.

4. **What is __enter__()?**  
   The method executed when entering the context.

5. **What is __exit__()?**  
   The method executed when leaving the context.

6. **What happens when an exception occurs inside with?**  
   The context manager's cleanup runs. The exception normally propagates unless the manager explicitly suppresses it.

7. **What is contextlib?**  
   A standard module containing context-manager utilities.

8. **What is @contextmanager?**  
   A decorator that converts a generator into a context manager.

9. **Can multiple files be opened in one with statement?**  
   Yes.

10. **What is the benefit of a custom context manager?**  
    It packages reusable setup and cleanup logic.

11. **Is open() a context manager?**  
    The file object returned by `open()` implements the context manager protocol.

12. **How does it help Data Engineering?**  
    It helps safely manage files and other resources during pipeline execution.

## Revision Challenge

Create a program that:
- Opens a source file.
- Converts all text to uppercase.
- Writes the result to another file.
- Reads the output file and displays it.

Expected output:

```text
PYTHON
DATA ENGINEERING
```

Solution:

```python
with open("source.txt", "w", encoding="utf-8") as file:
    file.write("Python\nData Engineering")

with open("source.txt", "r", encoding="utf-8") as source, \
     open("target.txt", "w", encoding="utf-8") as target:

    for line in source:
        target.write(line.upper())

with open("target.txt", "r", encoding="utf-8") as file:
    print(file.read())
```

