# File Paths and Directories – Practice Questions and Solutions

## Beginner Questions

### Q1. Display the current working directory.

```python
import os

print(os.getcwd())
```

Output:

The absolute path of the current working directory, for example:

```text
C:\Projects\Data-Engineering-Handbook
```

### Q2. List files and folders.

```python
import os

print(os.listdir("."))
```

Output:

The names of entries in the current directory. Exact values depend on your files.

### Q3. Create a directory.

```python
import os

os.makedirs("output", exist_ok=True)

print("Created")
```

Output:

```text
Created
```

### Q4. Join two path components.

```python
import os

path = os.path.join("data", "employees.csv")

print(path)
```

Output on Windows:

```text
data\employees.csv
```

### Q5. Check whether a directory exists.

```python
import os

print(os.path.isdir("output"))
```

If the directory exists:

```text
True
```

## Intermediate Questions

### Q6. Get a filename and extension using pathlib.

```python
from pathlib import Path

path = Path("data/employees.csv")

print(path.name)
print(path.suffix)
```

Output:

```text
employees.csv
.csv
```

### Q7. Get a filename without its extension.

```python
from pathlib import Path

path = Path("employees.csv")

print(path.stem)
```

Output:

```text
employees
```

### Q8. Find CSV files in a directory.

```python
from pathlib import Path

folder = Path("data")

for file in folder.glob("*.csv"):
    print(file.name)
```

Output:

The names of CSV files directly inside `data`.

### Q9. Find text files recursively.

```python
from pathlib import Path

folder = Path("output")

for file in folder.rglob("*.txt"):
    print(file)
```

Output:

The paths of matching text files in the folder and its subdirectories.

### Q10. Create nested directories.

```python
from pathlib import Path

folder = Path("output/reports/daily")

folder.mkdir(parents=True, exist_ok=True)

print("Created")
```

Output:

```text
Created
```

## Data Engineering Questions

### Q11. Find all CSV input files.

```python
from pathlib import Path

input_folder = Path("input")

files = list(input_folder.glob("*.csv"))

for file in files:
    print("Processing:", file.name)
```

Output depends on the CSV files present in `input`.

### Q12. Build a file path for a report.

```python
from pathlib import Path

base = Path("output")

report_folder = base / "reports"

report_folder.mkdir(parents=True, exist_ok=True)

report_path = report_folder / "sales_report.csv"

print(report_path)
```

Output:

```text
output\reports\sales_report.csv
```

### Q13. Identify CSV files and count them.

```python
from pathlib import Path

folder = Path("input")

files = list(folder.glob("*.csv"))

print("CSV count:", len(files))
```

Output for three CSV files:

```text
CSV count: 3
```

### Q14. Get the size of a file in bytes.

```python
from pathlib import Path

path = Path("sales.csv")

if path.exists():
    print(path.stat().st_size)
else:
    print("File not found")
```

Output depends on the file size. The value is in bytes.

## Interview Questions and Answers

1. **What is a file path?**  
   A location identifying a file or directory.

2. **What is an absolute path?**  
   A complete path to a resource.

3. **What is a relative path?**  
   A path interpreted relative to a base location.

4. **What does os.getcwd() return?**  
   The current working directory.

5. **What does os.chdir() do?**  
   Changes the current working directory.

6. **Difference between mkdir and makedirs?**  
   `mkdir()` creates one directory; `makedirs()` creates nested directories.

7. **What does os.listdir() return?**  
   A list of entry names in a directory.

8. **What is os.path.join()?**  
   A function that joins path components safely for the operating system.

9. **What is pathlib?**  
   An object-oriented API for working with paths.

10. **What is glob()?**  
    A pattern-based directory search.

11. **What is rglob()?**  
    A recursive pattern-based directory search.

12. **How do you check whether a path exists?**  
    Use `os.path.exists()` or `Path.exists()`.

13. **How do you remove a file using pathlib?**  
    Use `Path.unlink()`.

14. **How is pathlib useful in Data Engineering?**  
    It helps discover source files, create output paths and organize file-based ingestion.

## Revision Challenge

Write a program that:
- Finds all CSV files inside an input folder.
- Counts them.
- Displays their names.

Expected output if the folder contains `sales.csv`, `customers.csv` and `orders.csv`:

```text
sales.csv
customers.csv
orders.csv
Total CSV files: 3
```

Solution:

```python
from pathlib import Path

input_folder = Path("input")

files = list(input_folder.glob("*.csv"))

for file in files:
    print(file.name)

print("Total CSV files:", len(files))
```
