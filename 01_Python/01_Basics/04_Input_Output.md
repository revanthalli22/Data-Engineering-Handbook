# Python Input and Output – Complete Reference Notes

## 1. Introduction to Input and Output

Input and Output are fundamental programming operations.

**Input:** Receiving information from a user or another source.

**Output:** Displaying or returning information.

Python provides two important built-in functions:

- `input()` – receives user input.
- `print()` – displays output.

Example:

```python
name = input("Enter your name: ")

print("Welcome", name)
```

Input:

```text
Enter your name: Revanth
```

Output:

```text
Welcome Revanth
```

## 2. The print() Function

The `print()` function displays values and messages.

Syntax:

```python
print(*objects, sep=' ', end='\n')
```

Important parameters:
- `objects`: Values to display.
- `sep`: Separator between multiple values.
- `end`: What to print after the output.
- `file`: Destination for the output.
- `flush`: Whether to force flushing the output stream.

Example:

```python
name = "Revanth"
age = 25

print(name)
print(age)
print("Employee Name:", name)
```

Output:

```text
Revanth
25
Employee Name: Revanth
```

## 3. Printing Multiple Values

We can display multiple values using one print statement.

```python
name = "Revanth"
age = 25
city = "Chennai"

print(name, age, city)
```

Output:

```text
Revanth 25 Chennai
```

By default, Python separates multiple printed values with a space.

## 4. The sep Parameter

The `sep` parameter controls the separator between multiple printed values.

Default separator: space.

Example:

```python
print("Python", "SQL", "PySpark")
```

Output:

```text
Python SQL PySpark
```

Using a custom separator:

```python
print("Python", "SQL", "PySpark", sep=" | ")
```

Output:

```text
Python | SQL | PySpark
```

Another example:

```python
print("2026", "12", "03", sep="-")
```

Output:

```text
2026-12-03
```

## 5. The end Parameter

By default, `print()` moves to a new line after displaying the output.

The `end` parameter changes this behavior.

Example:

```python
print("Hello")
print("Python")
```

Output:

```text
Hello
Python
```

Using `end`:

```python
print("Hello", end=" ")
print("Python")
```

Output:

```text
Hello Python
```

Another example:

```python
print("Loading", end="...")
print("Completed")
```

Output:

```text
Loading...Completed
```

## 6. Escape Characters

Escape characters are special character sequences used inside strings.

| Escape character | Meaning |
|---|---|
| `\n` | New line |
| `\t` | Horizontal tab |
| `\\` | Backslash |
| `\'` | Single quotation mark |
| `\"` | Double quotation mark |
| `\r` | Carriage return |
| `\b` | Backspace |

### New line

```python
print("Hello\nPython")
```

Output:

```text
Hello
Python
```

### Tab

```python
print("Name\tAge\tCity")
print("Revanth\t25\tChennai")
```

### Backslash

```python
print("C:\\Users\\Revanth")
```

Output:

```text
C:\Users\Revanth
```

## 7. The input() Function

The `input()` function accepts information entered by a user.

Syntax:

```python
variable = input("Prompt message")
```

Example:

```python
name = input("Enter your name: ")

print("Hello", name)
```

Execution steps:

1. Python displays the prompt.
2. The user enters information.
3. Python receives the entered value as a string.
4. The value is assigned to the variable.
5. The program displays the value.

## 8. Important: input() Always Returns a String

This is one of the most important Python fundamentals.

Example:

```python
age = input("Enter your age: ")

print(age)
print(type(age))
```

If the user enters `25`, the output is:

```text
25
<class 'str'>
```

Even though the input looks like a number, Python receives it as a string.

To perform mathematical calculations, convert it into the appropriate numeric type.

## 9. Taking Integer Input

Use `int()` when you need an integer.

```python
age = int(input("Enter your age: "))

print(age)
print(type(age))
```

Input:

```text
25
```

Output:

```text
25
<class 'int'>
```

Calculation example:

```python
age = int(input("Enter your age: "))

next_year = age + 1

print("Next year age:", next_year)
```

Input: `25`

Output:

```text
Next year age: 26
```

## 10. Taking Float Input

Use `float()` when you need a decimal number.

```python
salary = float(input("Enter your salary: "))

print("Salary:", salary)
print(type(salary))
```

Input:

```text
35000.50
```

Output:

```text
Salary: 35000.5
<class 'float'>
```

## 11. Taking Multiple Inputs

Python supports receiving multiple values in one statement using `split()`.

Example:

```python
name, city = input("Enter name and city: ").split()

print(name)
print(city)
```

Input:

```text
Revanth Chennai
```

Output:

```text
Revanth
Chennai
```

### What is split()?

The `split()` method separates a string into a list of strings.

Example:

```python
text = "Python SQL PySpark"

result = text.split()

print(result)
```

Output:

```text
['Python', 'SQL', 'PySpark']
```

By default, `split()` separates at whitespace.

It can also use a specified separator:

```python
text = "Python,SQL,PySpark"

result = text.split(",")

print(result)
```

Output:

```text
['Python', 'SQL', 'PySpark']
```

## 12. Multiple Numeric Inputs Using map()

The `map()` function applies a function to each item in an iterable.

Example:

```python
a, b = map(int, input("Enter two numbers: ").split())

print("Sum:", a + b)
```

Input:

```text
10 20
```

Output:

```text
Sum: 30
```

Explanation:

1. `input()` receives text.
2. `split()` separates the values.
3. `map(int, ...)` converts each value to an integer.
4. Multiple assignment stores the converted values in `a` and `b`.
5. Python adds the numbers.

Important: In Python 3, `map()` returns an iterator, not a list.

## 13. Formatted Output Using f-Strings

An f-string allows variables and expressions to be inserted directly into a string.

Syntax:

```python
f"Text {variable}"
```

Example:

```python
name = "Revanth"
age = 25

print(f"My name is {name} and my age is {age}")
```

Output:

```text
My name is Revanth and my age is 25
```

### Calculations inside f-strings

```python
a = 10
b = 20

print(f"Total: {a + b}")
```

Output:

```text
Total: 30
```

### Decimal formatting

```python
price = 1250.5678

print(f"Price: {price:.2f}")
```

Output:

```text
Price: 1250.57
```

`.2f` formats the number to two decimal places.

### Percentage formatting

```python
success_rate = 0.9567

print(f"Success rate: {success_rate:.2%}")
```

Output:

```text
Success rate: 95.67%
```

## 14. Different String Formatting Methods

Python supports multiple approaches.

### Method 1: Comma-separated output

```python
name = "Revanth"
age = 25

print("Name:", name, "Age:", age)
```

### Method 2: String concatenation

```python
name = "Revanth"

print("Welcome " + name)
```

### Method 3: str.format()

```python
name = "Revanth"
age = 25

print("Name: {}, Age: {}".format(name, age))
```

### Method 4: f-strings

```python
name = "Revanth"
age = 25

print(f"Name: {name}, Age: {age}")
```

F-strings are generally the clearest and most convenient approach in modern Python.

## 15. Output Alignment

Python supports formatting values with alignment.

Example:

```python
name = "Revanth"
salary = 35000

print(f"{'Name':<15}{'Salary':>10}")
print(f"{name:<15}{salary:>10}")
```

Common alignment options:

| Symbol | Meaning |
|---|---|
| `<` | Left alignment |
| `>` | Right alignment |
| `^` | Center alignment |

This is useful for creating readable execution reports.

## 16. Printing to a File

The `print()` function can write output to a file using the `file` parameter.

Example:

```python
with open("output.txt", "w") as file:
    print("ETL pipeline completed", file=file)
```

This creates or overwrites `output.txt` and writes the message into it.

We will study file handling in detail later.

## 17. Real-World Data Engineering Applications

### Example 1: Pipeline configuration input

```python
pipeline_name = input("Enter pipeline name: ")
source_table = input("Enter source table: ")

print("Pipeline:", pipeline_name)
print("Source:", source_table)
```

### Example 2: Record count input

```python
extracted_records = int(input("Enter extracted records: "))
loaded_records = int(input("Enter loaded records: "))

failed_records = extracted_records - loaded_records

print(f"Extracted: {extracted_records}")
print(f"Loaded: {loaded_records}")
print(f"Failed: {failed_records}")
```

### Example 3: ETL execution report

```python
pipeline_name = "SALES_ETL"
source_database = "PostgreSQL"
target_database = "Azure SQL"

extracted_records = 50000
loaded_records = 48000
failed_records = extracted_records - loaded_records

print("\n========== ETL REPORT ==========")

print(f"Pipeline Name: {pipeline_name}")
print(f"Source Database: {source_database}")
print(f"Target Database: {target_database}")

print(f"Extracted Records: {extracted_records}")
print(f"Loaded Records: {loaded_records}")
print(f"Failed Records: {failed_records}")

print("================================")
```

### Example 4: Dynamic execution report

```python
pipeline_name = input("Pipeline name: ")
source_table = input("Source table: ")

record_count = int(input("Records processed: "))

print("\n========== PIPELINE REPORT ==========")
print(f"Pipeline: {pipeline_name}")
print(f"Source Table: {source_table}")
print(f"Records Processed: {record_count}")
print("Status: Completed")
```

## 18. Common Mistakes

1. Forgetting that `input()` returns a string.
2. Trying to add an integer directly to a string.
3. Forgetting to convert numeric input.
4. Providing an invalid number of values during unpacking.
5. Forgetting the `f` before an f-string.
6. Using incorrect escape characters.
7. Confusing `sep` and `end`.
8. Forgetting that `split()` returns a list of strings.
9. Assuming `map()` returns a list in Python 3.
10. Not validating user input before conversion.

## 19. Important Interview Questions

1. What are input and output operations in Python?
2. What is the purpose of `print()`?
3. What does `input()` return?
4. How do you accept integer input?
5. What is the purpose of `sep`?
6. What is the purpose of `end`?
7. What are escape characters?
8. What is an f-string?
9. What is the difference between concatenation and f-strings?
10. How do you accept multiple inputs in one statement?
11. What is the purpose of `split()`?
12. What is the purpose of `map()`?
13. How do you format decimal values to two places?
14. How can you print formatted output to a file?
15. How would you generate an ETL execution report using Python?
16. Why is type conversion necessary when receiving user input?
17. What happens if a user enters text when an integer is expected?

## 20. Quick Revision

| Concept | Syntax |
|---|---|
| Print | `print(value)` |
| Input | `input("Enter value: ")` |
| Integer input | `int(input())` |
| Float input | `float(input())` |
| Multiple input | `input().split()` |
| Numeric multiple input | `map(int, input().split())` |
| Separator | `print(a, b, sep="-")` |
| Ending | `print(a, end=" ")` |
| New line | `\n` |
| Tab | `\t` |
| f-string | `f"Hello {name}"` |
| Decimal formatting | `f"{price:.2f}"` |
| Percentage formatting | `f"{rate:.2%}"` |
| Output to file | `print(value, file=file)` |

**End of Topic 04 – Python Input and Output**
