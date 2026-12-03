# Python Variables – Complete Notes

## 1. Introduction to Variables

A variable is a name that refers to a value in a Python program.

Variables allow programmers to store, access, reuse and modify data while executing a program.

### Why do we need variables?

Consider a program that processes employee information.

Without variables, we might repeatedly write the employee's name, salary and department throughout the program.

Using variables, we can store the information once and reuse it whenever required.

Example:

```python
employee_name = "Revanth"
salary = 30000
department = "Data Engineering"

print(employee_name)
print(salary)
print(department)
```

Output:

```text
Revanth
30000
Data Engineering
```

## 2. Variable Syntax

General syntax:

```python
variable_name = value
```

Explanation:

- `variable_name`: Name given to the variable.
- `=`: Assignment operator.
- `value`: Data assigned to the variable.

Example:

```python
name = "Revanth"
age = 25
salary = 35000
```

Python associates each variable name with its assigned value.

## 3. Assignment Operator (=)

The assignment operator assigns a value to a variable.

Example:

```python
number = 100
```

Here, the value `100` is assigned to the variable `number`.

Important: `=` is an assignment operator, not an equality comparison operator.

Equality comparison uses `==`, which we will study in operators.

## 4. Printing Variables

The `print()` function displays information on the screen.

Example:

```python
name = "Revanth"
age = 25

print(name)
print(age)
```

Output:

```text
Revanth
25
```

We can also print descriptive messages:

```python
name = "Revanth"

print("Employee Name:", name)
```

Output:

```text
Employee Name: Revanth
```

## 5. Variable Reassignment

Reassignment means assigning a new value to an existing variable.

Example:

```python
records = 1000

print(records)

records = 2500

print(records)
```

Output:

```text
1000
2500
```

The variable now refers to the updated value.

## 6. Python Is Dynamically Typed

Python is a dynamically typed programming language.

This means we do not need to explicitly declare a variable's data type before assigning a value.

Example:

```python
value = 100

value = "Python"

value = 25.5

print(value)
```

Output:

```text
25.5
```

Python determines the type of the value at runtime.

The same variable name can refer to values of different types at different points in the program.

## 7. Checking the Type of a Variable

Python provides the built-in `type()` function to identify the type of a value.

Example:

```python
name = "Revanth"
age = 25
salary = 35000.50

print(type(name))
print(type(age))
print(type(salary))
```

Output:

```text
<class 'str'>
<class 'int'>
<class 'float'>
```

Data types will be covered in detail in the next topic.

## 8. Rules for Naming Variables

Python follows specific rules for naming variables.

### Rule 1: Variable names must start with a letter or underscore.

Valid:

```python
name = "Revanth"
_employee = "Ravi"
```

Invalid:

```python
1name = "Revanth"
```

### Rule 2: Variable names can contain letters, numbers and underscores.

Valid:

```python
employee1 = "Ravi"
employee_2 = "Kumar"
```

### Rule 3: Spaces are not allowed.

Valid:

```python
employee_name = "Revanth"
```

Invalid:

```python
employee name = "Revanth"
```

### Rule 4: Special characters are not allowed in variable names.

Invalid:

```python
employee@name = "Revanth"
```

### Rule 5: Python is case-sensitive.

Example:

```python
name = "Revanth"
Name = "Kumar"

print(name)
print(Name)
```

Output:

```text
Revanth
Kumar
```

`name` and `Name` are two different identifiers.

### Rule 6: Python keywords cannot be used as variable names.

Examples of reserved keywords:

- if
- else
- for
- while
- class
- def
- return
- True
- False

Invalid:

```python
class = "Data Engineering"
```

## 9. Python Variable Naming Convention

Python generally follows the snake_case naming convention.

Snake case means using lowercase letters and underscores to separate words.

Recommended:

```python
employee_name = "Revanth"
total_records = 5000
source_database = "PostgreSQL"
pipeline_status = "Success"
customer_id = 101
```

Avoid unclear variable names:

```python
a = "Revanth"
x = 5000
abc = "Success"
```

Use meaningful names that explain what the variable represents.

## 10. Multiple Variable Assignment

Python allows multiple variables to be assigned in a single statement.

Example:

```python
name, age, city = "Revanth", 25, "Chennai"

print(name)
print(age)
print(city)
```

Output:

```text
Revanth
25
Chennai
```

Each variable receives its corresponding value.

## 11. Assigning the Same Value to Multiple Variables

Python also allows one value to be assigned to multiple variables.

Example:

```python
a = b = c = 100

print(a)
print(b)
print(c)
```

Output:

```text
100
100
100
```

All three variables refer to the assigned value.

## 12. Variable Unpacking

Variable unpacking means assigning individual elements from a collection to multiple variables.

Example:

```python
employee = ("Revanth", 25, "Data Engineering")

name, age, department = employee

print(name)
print(age)
print(department)
```

Output:

```text
Revanth
25
Data Engineering
```

The number of variables must match the number of elements when using ordinary unpacking.

We will study tuples and unpacking further in the data structures module.

## 13. Updating Variables Using Their Existing Values

A variable can be updated using its previous value.

Example:

```python
total_records = 1000

total_records = total_records + 500

print(total_records)
```

Output:

```text
1500
```

Explanation:

1. Initially, `total_records` contains 1000.
2. Python calculates 1000 + 500.
3. The result 1500 is assigned back to the variable.

This pattern is useful for maintaining counters and accumulating totals.

## 14. Augmented Assignment Operators

Python provides shorter syntax for updating variables.

Example:

```python
records = 1000

records += 500

print(records)
```

Output:

```text
1500
```

Common augmented assignment operators:

| Operator | Meaning |
|---|---|
| `+=` | Add and assign |
| `-=` | Subtract and assign |
| `*=` | Multiply and assign |
| `/=` | Divide and assign |
| `//=` | Floor divide and assign |
| `%=` | Modulus and assign |
| `**=` | Power and assign |

Example:

```python
number = 10

number += 5
print(number)  # 15

number -= 3
print(number)  # 12

number *= 2
print(number)  # 24
```

## 15. Constants in Python

A constant is a value that programmers intend to keep unchanged throughout a program.

Python does not enforce constants in the same way as some other languages.

Instead, programmers use uppercase variable names as a convention.

Example:

```python
PI = 3.14159
MAX_RETRIES = 3
DATABASE_NAME = "customer_db"
```

These names indicate that the values should not normally be changed.

## 16. Deleting a Variable

Python provides the `del` keyword to delete a variable name.

Example:

```python
name = "Revanth"

print(name)

del name
```

After deleting the variable, trying to access `name` raises a `NameError`.

## 17. Common Mistakes

### Mistake 1: Using a variable before assigning it

Incorrect:

```python
print(name)

name = "Revanth"
```

Python raises a `NameError` because the variable has not been assigned before use.

Correct:

```python
name = "Revanth"

print(name)
```

### Mistake 2: Using spaces in variable names

Incorrect:

```python
employee name = "Revanth"
```

Correct:

```python
employee_name = "Revanth"
```

### Mistake 3: Confusing assignment with comparison

Assignment:

```python
age = 25
```

Equality comparison:

```python
age == 25
```

We will explore comparison in the operators module.

### Mistake 4: Incorrect capitalization

```python
employee_name = "Revanth"

print(Employee_Name)
```

This produces a `NameError` because Python treats different capitalization as different identifiers.

## 18. Important Built-in Functions Related to Variables

| Function | Purpose |
|---|---|
| `print()` | Displays a value |
| `type()` | Identifies a value's type |
| `id()` | Returns an object's identity |
| `input()` | Accepts input from the user |

Example:

```python
name = input("Enter your name: ")

print("Welcome", name)
```

Example output:

```text
Enter your name: Revanth
Welcome Revanth
```

Note: `input()` returns text. We will learn how to convert input into numeric values in the data types and type conversion modules.

## 19. Real-World Applications of Variables

Variables are used in almost every Python application.

Examples:

1. Web applications – storing usernames and passwords during processing.
2. Data Engineering – storing source and target table names.
3. ETL pipelines – maintaining extracted and loaded record counts.
4. APIs – storing endpoint URLs and response data.
5. Data processing – maintaining counters, totals and processing results.
6. Automation – storing file paths, execution status and configuration values.

### Data Engineering Example

Consider an ETL pipeline that extracts customer data from PostgreSQL and loads it into Azure SQL.

```python
source_database = "PostgreSQL"
source_table = "customers"

target_database = "Azure SQL"
target_table = "customer_staging"

extracted_records = 50000
loaded_records = 48000
failed_records = 2000

pipeline_status = "Completed"

print("ETL EXECUTION REPORT")
print("--------------------")
print("Source Database:", source_database)
print("Source Table:", source_table)
print("Target Database:", target_database)
print("Target Table:", target_table)
print("Extracted Records:", extracted_records)
print("Loaded Records:", loaded_records)
print("Failed Records:", failed_records)
print("Pipeline Status:", pipeline_status)
```

This demonstrates how variables help maintain pipeline configuration and execution information.

## 20. Key Points to Remember

1. Variables are names associated with values.
2. Python does not require explicit variable type declarations.
3. Python is dynamically typed.
4. Variable names are case-sensitive.
5. Use snake_case for variable naming.
6. Avoid Python reserved keywords as variable names.
7. Variables can be reassigned.
8. Multiple variables can be assigned in one statement.
9. Constants are conventionally written in uppercase.
10. Variables are essential for data processing and ETL development.

## 21. Interview Questions

1. What is a variable in Python?
2. What is dynamic typing?
3. Does Python require variable declaration?
4. What is the difference between assignment and reassignment?
5. What is the difference between `=` and `==`?
6. Is Python case-sensitive?
7. What are the rules for naming variables?
8. What is snake_case?
9. How do you assign multiple variables in one statement?
10. What are constants in Python?
11. What happens when you access an undefined variable?
12. How do you check the type of a variable?
13. What is variable unpacking?
14. What are augmented assignment operators?
15. How are variables useful in ETL pipelines?

---

**End of Topic 01 – Python Variables**

Next topic: Python Data Types and Type Conversion.
