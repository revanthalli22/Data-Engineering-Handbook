# Python File Handling – Text Files

## 1. What Is File Handling?

File handling means creating, opening, reading, writing, updating and deleting files using Python.

In Data Engineering, files are commonly used for:
- Reading source data.
- Writing pipeline logs.
- Storing configuration.
- Creating error reports.
- Processing input and output files.

Python provides built-in functions for file operations.

## 2. The open() Function

The `open()` function opens a file.

Syntax:

```python
file = open("filename.txt", "mode")
```

Parameters:
- Filename: File path.
- Mode: Operation to perform.

Example:

```python
file = open("sample.txt", "r")
```

This opens `sample.txt` in read mode.

## 3. File Modes

| Mode | Meaning |
|---|---|
| `r` | Read an existing file |
| `w` | Write; creates or truncates the file |
| `a` | Append; creates file if missing |
| `x` | Create a new file; fails if it exists |
| `r+` | Read and write an existing file |
| `w+` | Read and write; truncates or creates |
| `a+` | Read and append; creates if missing |
| `b` | Binary mode modifier |
| `t` | Text mode modifier; default |

Examples:
- `rb`: Read binary file.
- `wb`: Write binary file.
- `rt`: Read text file.

Important: `w` deletes the existing contents when the file is opened.

## 4. Reading a File

### read()

Reads the entire remaining file content as a string.

```python
file = open("sample.txt", "r")

content = file.read()

print(content)

file.close()
```

### read(size)

Reads a specified number of characters in text mode.

```python
file = open("sample.txt", "r")

content = file.read(5)

print(content)

file.close()
```

### readline()

Reads one line at a time.

```python
file = open("sample.txt", "r")

line = file.readline()

print(line)

file.close()
```

### readlines()

Returns the remaining lines as a list of strings.

```python
file = open("sample.txt", "r")

lines = file.readlines()

print(lines)

file.close()
```

## 5. Writing to a File

The `write()` method writes a string.

```python
file = open("sample.txt", "w")

file.write("Hello Python")

file.close()
```

If the file already exists, its previous content is replaced.

Use `\n` to insert a new line.

```python
file = open("sample.txt", "w")

file.write("Python\n")
file.write("Data Engineering\n")

file.close()
```

## 6. Appending to a File

Append mode adds content at the end without removing existing content.

```python
file = open("sample.txt", "a")

file.write("New record\n")

file.close()
```

## 7. Iterating Through a File

A file object can be iterated line by line.

```python
file = open("sample.txt", "r")

for line in file:
    print(line.strip())

file.close()
```

`strip()` removes leading and trailing whitespace, including newline characters.

Iterating directly over the file is generally more memory-efficient than reading all lines into a list.

## 8. File Pointer

A file pointer indicates the current position in a file.

### tell()

Returns the current position.

### seek()

Moves the pointer to a specified position.

```python
file = open("sample.txt", "r")

print(file.tell())

file.read(5)

print(file.tell())

file.seek(0)

print(file.tell())

file.close()
```

For text files, `tell()` returns an opaque position marker suitable for seeking back to a position previously returned by `tell()`.

## 9. Closing a File

Always close a file when finished if you open it manually.

```python
file = open("sample.txt", "r")

content = file.read()

file.close()
```

The context manager approach using `with` is safer and is covered in topic 05.

## 10. Checking Whether a File Is Closed

```python
file = open("sample.txt", "r")

print(file.closed)

file.close()

print(file.closed)
```

Output:

```text
False
True
```

## 11. Deleting a File

Python provides `os.remove()`.

```python
import os

if os.path.exists("sample.txt"):
    os.remove("sample.txt")
```

The existence check prevents a missing-file error.

## 12. Character Encoding

Text files use character encodings such as UTF-8.

Specify encoding explicitly when reading or writing text.

```python
file = open("sample.txt", "w", encoding="utf-8")

file.write("Data Engineering")

file.close()
```

UTF-8 is a common choice for text data.

## 13. Data Engineering Example – Pipeline Logs

```python
file = open("pipeline_log.txt", "a", encoding="utf-8")

file.write("Sales pipeline completed\n")

file.close()
```

Append mode helps preserve earlier log entries.

## 14. Common Mistakes

1. Opening a file in `r` mode when it does not exist.
2. Accidentally using `w` and deleting existing content.
3. Forgetting to close a manually opened file.
4. Using the wrong encoding.
5. Reading a very large file entirely into memory.
6. Forgetting newline characters when writing multiple records.
7. Using the wrong file path.

## 15. Interview Questions and Answers

### Q1. What is file handling?

File handling is the process of creating, reading, writing, appending, updating and deleting files.

### Q2. What is open()?

`open()` is a built-in Python function used to open a file and return a file object.

### Q3. What is the difference between read() and readline()?

`read()` reads the remaining content, while `readline()` reads one line.

### Q4. What does readlines() do?

It reads the remaining lines and returns them as a list.

### Q5. What is the difference between write and append mode?

`w` truncates existing content; `a` preserves existing content and writes at the end.

### Q6. What does x mode do?

It creates a new file and raises `FileExistsError` if the file already exists.

### Q7. What does close() do?

It closes the file object and releases the associated resource.

### Q8. What is tell()?

It returns the current file position marker.

### Q9. What is seek()?

It moves the file position to a specified location.

### Q10. Why use UTF-8?

UTF-8 supports a wide range of characters and is widely used for text files.

### Q11. How do you read a large text file?

Iterate over the file line by line rather than loading the entire file into memory.

### Q12. What is the difference between text and binary mode?

Text mode works with strings and applies encoding/decoding. Binary mode works with bytes.

### Q13. How do you delete a file?

Use `os.remove()` after checking that the file exists.

### Q14. Why is file handling important in Data Engineering?

It supports ingestion of source files, pipeline logging, configuration management and creation of output reports.

## Quick Revision

- `open()` – Open a file.
- `read()` – Read content.
- `readline()` – Read one line.
- `readlines()` – Read lines into a list.
- `write()` – Write content.
- `a` mode – Append content.
- `close()` – Close the file.
- `seek()` – Move file position.
- `tell()` – Get file position.
