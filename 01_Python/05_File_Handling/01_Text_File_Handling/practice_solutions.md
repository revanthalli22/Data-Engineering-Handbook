# Text File Handling – Practice Questions and Solutions

## Beginner Questions

### Q1. Create a file and write a message.

```python
file = open("hello.txt", "w", encoding="utf-8")
file.write("Hello Python")
file.close()
```

Expected file content:

```text
Hello Python
```

### Q2. Read the contents of a file.

Assume `hello.txt` contains `Hello Python`.

```python
file = open("hello.txt", "r", encoding="utf-8")

content = file.read()

print(content)

file.close()
```

Output:

```text
Hello Python
```

### Q3. Write three lines into a file.

```python
file = open("skills.txt", "w", encoding="utf-8")

file.write("Python\n")
file.write("SQL\n")
file.write("PySpark\n")

file.close()
```

Expected file content:

```text
Python
SQL
PySpark
```

### Q4. Read the first line.

Assume the file contains three skill names on separate lines.

```python
file = open("skills.txt", "r", encoding="utf-8")

print(file.readline().strip())

file.close()
```

Output:

```text
Python
```

### Q5. Read all lines as a list.

```python
file = open("skills.txt", "r", encoding="utf-8")

lines = file.readlines()

print(lines)

file.close()
```

Output:

```text
['Python\n', 'SQL\n', 'PySpark\n']
```

### Q6. Append a new skill.

```python
file = open("skills.txt", "a", encoding="utf-8")

file.write("Azure Data Factory\n")

file.close()
```

Expected file content:

```text
Python
SQL
PySpark
Azure Data Factory
```

## Intermediate Questions

### Q7. Count the number of lines.

```python
file = open("skills.txt", "r", encoding="utf-8")

count = 0

for line in file:
    count += 1

file.close()

print(count)
```

Output:

```text
4
```

### Q8. Count words in a file.

Assume the file contains `Python for Data Engineering`.

```python
file = open("hello.txt", "r", encoding="utf-8")

content = file.read()

file.close()

print(len(content.split()))
```

Output:

```text
4
```

### Q9. Search for a keyword.

```python
file = open("hello.txt", "r", encoding="utf-8")

content = file.read()

file.close()

print("Python" in content)
```

Output:

```text
True
```

### Q10. Copy the contents of one file to another.

```python
source = open("hello.txt", "r", encoding="utf-8")

content = source.read()

source.close()

target = open("copy.txt", "w", encoding="utf-8")

target.write(content)

target.close()

print("Copied successfully")
```

Output:

```text
Copied successfully
```

### Q11. Count occurrences of SUCCESS.

Assume the file contains:

```text
SUCCESS
FAILED
SUCCESS
```

```python
file = open("status.txt", "r", encoding="utf-8")

content = file.read()

file.close()

print(content.count("SUCCESS"))
```

Output:

```text
2
```

## Data Engineering Questions

### Q12. Create a pipeline log.

```python
file = open("pipeline.log", "a", encoding="utf-8")

file.write("Sales pipeline completed successfully\n")

file.close()

print("Log written")
```

Output:

```text
Log written
```

### Q13. Count successful pipeline records.

Assume the file contains:

```text
SUCCESS
FAILED
SUCCESS
SUCCESS
```

```python
file = open("pipeline.log", "r", encoding="utf-8")

success_count = 0

for line in file:
    if line.strip() == "SUCCESS":
        success_count += 1

file.close()

print("Successful pipelines:", success_count)
```

Output:

```text
Successful pipelines: 3
```

### Q14. Read a large file line by line and count records.

```python
file = open("records.txt", "r", encoding="utf-8")

count = 0

for line in file:
    if line.strip():
        count += 1

file.close()

print("Records:", count)
```

If the file has three non-empty lines, output:

```text
Records: 3
```

## Interview Questions and Answers

1. **What is file handling?**  
   Creating, reading, writing, appending and deleting files.

2. **What is open()?**  
   A built-in function that opens a file and returns a file object.

3. **Difference between read() and readline()?**  
   `read()` reads the remaining content; `readline()` reads one line.

4. **What does readlines() return?**  
   A list of the remaining lines.

5. **Difference between w and a?**  
   `w` truncates the file; `a` appends at the end.

6. **What is x mode?**  
   Exclusive creation mode. It fails if the file already exists.

7. **What is tell()?**  
   It returns the current file position marker.

8. **What is seek()?**  
   It changes the file position.

9. **Why close a file?**  
   To release the file resource and flush pending writes.

10. **How do you read large files efficiently?**  
    Iterate line by line instead of loading everything into memory.

11. **What is UTF-8?**  
    A widely used text encoding that supports many languages and characters.

12. **What is the use of file handling in Data Engineering?**  
    Reading input files, writing logs, handling configuration and generating reports.

## Revision Challenge

Create a program that:
- Reads a text file.
- Counts total lines.
- Counts lines containing `SUCCESS`.
- Displays both counts.

Expected output for a file with three lines, two containing SUCCESS:

```text
Total lines: 3
Successful lines: 2
```

Solution:

```python
file = open("pipeline.log", "r", encoding="utf-8")

total_lines = 0
success_lines = 0

for line in file:
    total_lines += 1

    if "SUCCESS" in line:
        success_lines += 1

file.close()

print("Total lines:", total_lines)
print("Successful lines:", success_lines)
```
