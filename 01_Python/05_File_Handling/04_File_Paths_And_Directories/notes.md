# Python File Handling – File Paths and Directories

## 1. What Is a File Path?

A file path tells Python where a file or directory is located.

Example:

```text
C:\Users\Revanth\Documents\data.csv
```

It identifies the location of `data.csv`.

## 2. Types of File Paths

### Absolute Path

An absolute path specifies the complete location of a file.

Example:

```text
C:\Data\employees.csv
```

### Relative Path

A relative path specifies a location relative to the current working directory.

Example:

```text
data\employees.csv
```

## 3. Current Working Directory

The current working directory is the directory from which relative paths are resolved.

Use `os.getcwd()`:

```python
import os

print(os.getcwd())
```

Change it using `os.chdir()`:

```python
import os

os.chdir("C:/Data")

print(os.getcwd())
```

Changing the working directory affects relative file paths used by the process.

## 4. The os Module

Python's `os` module provides operating-system-related file and directory operations.

```python
import os
```

Useful functions:

| Function | Purpose |
|---|---|
| `os.getcwd()` | Get current directory |
| `os.chdir()` | Change current directory |
| `os.listdir()` | List directory contents |
| `os.mkdir()` | Create one directory |
| `os.makedirs()` | Create nested directories |
| `os.remove()` | Delete a file |
| `os.rmdir()` | Remove an empty directory |
| `os.path.exists()` | Check existence |
| `os.path.isfile()` | Check whether path is a file |
| `os.path.isdir()` | Check whether path is a directory |
| `os.path.join()` | Combine path components |

## 5. List Files and Directories

```python
import os

files = os.listdir("data")

for item in files:
    print(item)
```

This lists the entries directly inside the specified directory.

## 6. Create Directories

### mkdir()

Creates one directory.

```python
import os

os.mkdir("output")
```

It raises an error if the directory already exists.

### makedirs()

Creates nested directories.

```python
import os

os.makedirs("output/reports/daily", exist_ok=True)
```

`exist_ok=True` prevents an error if the directory already exists.

## 7. Join Paths

Use `os.path.join()` rather than manually concatenating path strings.

```python
import os

path = os.path.join("data", "employees.csv")

print(path)
```

This creates a path using the correct separator for the operating system.

## 8. Check Whether a Path Exists

```python
import os

path = "employees.csv"

if os.path.exists(path):
    print("Path exists")
else:
    print("Path does not exist")
```

## 9. Check File or Directory

```python
import os

print(os.path.isfile("employees.csv"))
print(os.path.isdir("data"))
```

## 10. Delete Files and Directories

Delete a file:

```python
import os

if os.path.isfile("old.csv"):
    os.remove("old.csv")
```

Remove an empty directory:

```python
import os

if os.path.isdir("old_folder"):
    os.rmdir("old_folder")
```

`os.rmdir()` only removes an empty directory.

## 11. The pathlib Module

`pathlib` provides an object-oriented way to work with paths.

```python
from pathlib import Path

path = Path("data/employees.csv")

print(path.name)
print(path.stem)
print(path.suffix)
print(path.parent)
```

Output:

```text
employees.csv
employees
.csv
data
```

## 12. Useful pathlib Operations

| Method/property | Purpose |
|---|---|
| `Path.cwd()` | Current directory |
| `Path.home()` | User home directory |
| `Path.exists()` | Check existence |
| `Path.is_file()` | Check file |
| `Path.is_dir()` | Check directory |
| `Path.mkdir()` | Create directory |
| `Path.iterdir()` | Iterate directory entries |
| `Path.glob()` | Match patterns |
| `Path.rglob()` | Search recursively |
| `Path.name` | File or directory name |
| `Path.stem` | Filename without suffix |
| `Path.suffix` | File extension |
| `Path.parent` | Parent directory |

## 13. Create and Read a File Using pathlib

```python
from pathlib import Path

path = Path("output.txt")

path.write_text("Hello Python", encoding="utf-8")

content = path.read_text(encoding="utf-8")

print(content)
```

For CSV or JSON processing, continue using their respective modules. `pathlib` can provide the file path.

## 14. Find All CSV Files

```python
from pathlib import Path

folder = Path("data")

for file in folder.glob("*.csv"):
    print(file.name)
```

Find files recursively:

```python
for file in folder.rglob("*.csv"):
    print(file)
```

## 15. os vs pathlib

| os.path | pathlib |
|---|---|
| Function-based API | Object-oriented API |
| Uses path strings | Uses Path objects |
| `os.path.exists(path)` | `Path(path).exists()` |
| `os.path.join(a, b)` | `Path(a) / b` |
| Common in older code | Convenient for modern Python |

Both are valid. `pathlib` is often more readable for new Python applications.

## 16. Data Engineering Example

A pipeline may receive daily files in an input directory.

```python
from pathlib import Path

input_folder = Path("input")

for file in input_folder.glob("*.csv"):
    print("Processing:", file.name)
```

This can be used to discover files before ingestion.

## 17. Common Mistakes

1. Confusing absolute and relative paths.
2. Assuming the script's directory is always the current working directory.
3. Using hard-coded Windows separators.
4. Creating a directory without checking whether it exists.
5. Trying to remove a non-empty directory with `os.rmdir()`.
6. Assuming a path exists without checking.
7. Confusing file extensions and complete filenames.

## 18. Interview Questions and Answers

### Q1. What is a file path?

A location that identifies a file or directory.

### Q2. What is an absolute path?

A path that specifies the complete location.

### Q3. What is a relative path?

A path resolved relative to a base location, commonly the current working directory.

### Q4. What is os.getcwd()?

It returns the current working directory.

### Q5. What is os.chdir()?

It changes the current working directory.

### Q6. Difference between mkdir and makedirs?

`mkdir()` creates one directory; `makedirs()` can create nested directories.

### Q7. What is os.listdir()?

It returns the names of entries in a directory.

### Q8. What is os.path.join()?

It joins path components using the appropriate operating-system separator.

### Q9. What is pathlib?

A modern, object-oriented library for working with file system paths.

### Q10. Difference between os and pathlib?

`os` provides operating-system functions and path utilities; `pathlib` represents paths as objects with useful methods and properties.

### Q11. What is glob()?

It finds directory entries matching a pattern, such as `*.csv`.

### Q12. What is rglob()?

It searches recursively through subdirectories using a pattern.

### Q13. How do you check whether a path is a file?

Use `Path.is_file()` or `os.path.isfile()`.

### Q14. How are paths useful in Data Engineering?

They help discover source files, organize ingestion folders, identify output destinations and manage archival directories.

## Quick Revision

- Absolute path = Complete location.
- Relative path = Location relative to a base.
- `os.getcwd()` = Current directory.
- `os.listdir()` = List entries.
- `os.makedirs()` = Create nested directories.
- `os.path.join()` = Combine path components.
- `Path.glob()` = Match files.
- `Path.rglob()` = Search recursively.
