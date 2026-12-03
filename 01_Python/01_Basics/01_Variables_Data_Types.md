# Python Variables and Data Types – Complete Reference Notes

## 1. Introduction to Python

Python is a high-level, general-purpose programming language.

It is widely used for:
- Data Engineering
- Data Science
- Machine Learning
- Web Development
- Automation
- API Development
- Data Analysis

Python is popular because its syntax is readable and relatively easy to learn.

### Why Python is important in Data Engineering

Python helps Data Engineers:
- Extract data from different sources.
- Transform and clean data.
- Load data into databases and data warehouses.
- Automate ETL pipelines.
- Process CSV, JSON and Parquet files.
- Connect to APIs and databases.
- Work with Pandas, NumPy and PySpark.

## 2. What is a Variable?

A variable is a name that refers to a value in a Python program.

Variables allow us to store, access, reuse and modify data.

Example:

```python
employee_name = "Revanth"
salary = 35000
department = "Data Engineering"

print(employee_name)
print(salary)
print(department)
```

Output:

```text
Revanth
35000
Data Engineering
```

Explanation:

- `employee_name` is a variable.
- `"Revanth"` is its value.
- `=` is the assignment operator.
- `print()` displays the value.

### Why do we need variables?

Consider an ETL application that processes customer records.

We may need to store:
- Source database.
- Target database.
- Customer ID.
- Number of extracted records.
- Number of loaded records.
- Pipeline status.

Variables allow us to store these values and reuse them throughout the program.

## 3. Variable Syntax

General syntax:

```python
variable_name = value
```

Examples:

```python
name = "Revanth"
age = 25
salary = 35000.50
is_active = True
```

Python determines the data type from the assigned value.

## 4. Assignment and Reassignment

### Assignment

Assignment means giving a value to a variable.

```python
records = 1000
```

### Reassignment

Reassignment means assigning a new value to an existing variable.

```python
records = 1000

records = 2500

print(records)
```

Output:

```text
2500
```

The variable now refers to the updated value.

## 5. Dynamic Typing

Python is dynamically typed.

This means we do not need to declare the data type explicitly before assigning a value.

Example:

```python
value = 100
print(type(value))

value = "Python"
print(type(value))

value = 25.5
print(type(value))
```

Output:

```text
<class 'int'>
<class 'str'>
<class 'float'>
```

Python determines the type at runtime.

Important: Python variables can refer to different types of values at different times.

## 6. Rules for Naming Variables

Python follows naming rules.

### Rule 1: Start with a letter or underscore

Valid:

```python
name = "Revanth"
_employee = "Ravi"
```

Invalid:

```python
1name = "Revanth"
```

### Rule 2: Use letters, numbers and underscores

Valid:

```python
employee1 = "Ravi"
employee_2 = "Kumar"
```

### Rule 3: Spaces are not allowed

Valid:

```python
employee_name = "Revanth"
```

Invalid:

```python
employee name = "Revanth"
```

### Rule 4: Special characters are not allowed

Invalid:

```python
employee@name = "Revanth"
```

### Rule 5: Python is case-sensitive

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

`name` and `Name` are different identifiers.

### Rule 6: Reserved keywords cannot be variable names

Examples of Python keywords:

- if
- else
- for
- while
- class
- def
- return
- True
- False
- None

Invalid:

```python
class = "Python"
```

## 7. Variable Naming Convention

Python generally follows `snake_case`.

Snake case means lowercase words separated by underscores.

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
a = 5000
x = "Success"
```

Use meaningful names that explain the purpose of the variable.

## 8. Multiple Variable Assignment

Python allows multiple variables to be assigned in one statement.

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

The number of variables must match the number of assigned values.

## 9. Same Value Assignment

One value can be assigned to multiple variables.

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

All three variables refer to the same assigned object.

## 10. Variable Unpacking

Variable unpacking assigns individual elements from an iterable to multiple variables.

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

The number of variables must match the number of elements in ordinary unpacking.

## 11. Updating Variables

A variable can be updated using its existing value.

```python
total_records = 1000

total_records = total_records + 500

print(total_records)
```

Output:

```text
1500
```

Python calculates the new value and assigns it back to the variable.

## 12. Augmented Assignment

Augmented assignment operators provide shorter ways to update variables.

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
print(number)

number -= 3
print(number)

number *= 2
print(number)
```

Output:

```text
15
12
24
```

## 13. Constants

A constant is a value that programmers intend not to change.

Python does not enforce ordinary variable constants. Uppercase names are used by convention.

```python
PI = 3.14159
MAX_RETRIES = 3
DATABASE_NAME = "customer_db"
```

These names indicate that the values should remain unchanged.

## 14. Deleting a Variable

The `del` keyword deletes a variable name.

```python
name = "Revanth"

print(name)

del name
```

Trying to access `name` afterward raises a `NameError`.

---

# PART 2 – PYTHON DATA TYPES

## 15. What is a Data Type?

A data type defines the kind of value represented by an object.

For example:
- `100` is an integer.
- `25.5` is a floating-point number.
- `"Python"` is a string.
- `True` is a Boolean value.

Data types help Python understand what operations can be performed on values.

## 16. Main Categories of Python Data Types

| Category | Data type | Example |
|---|---|---|
| Numeric | int | `100` |
| Numeric | float | `25.5` |
| Numeric | complex | `2 + 3j` |
| Boolean | bool | `True` |
| Text | str | `"Python"` |
| Sequence | list | `[10, 20, 30]` |
| Sequence | tuple | `(10, 20, 30)` |
| Sequence | range | `range(5)` |
| Set | set | `{10, 20, 30}` |
| Set | frozenset | `frozenset({1, 2})` |
| Mapping | dict | `{"name": "Revanth"}` |
| Special | NoneType | `None` |

## 17. Numeric Data Types

### 17.1 Integer – int

An integer is a whole number without a decimal point.

Examples:

```python
age = 25
records = 1000
temperature = -5

print(type(age))
```

Output:

```text
<class 'int'>
```

Integer values can be positive, negative or zero.

### 17.2 Float – float

A float represents a number with a decimal point.

Examples:

```python
salary = 35000.50
price = 99.99
percentage = 85.5

print(type(salary))
```

Output:

```text
<class 'float'>
```

Common applications:
- Salaries.
- Product prices.
- Measurements.
- Percentages.
- Financial calculations.

For financial applications requiring exact decimal arithmetic, Python's `decimal.Decimal` is often preferable to binary floating-point.

### 17.3 Complex – complex

Complex numbers contain real and imaginary components.

Example:

```python
number = 2 + 3j

print(number)
print(type(number))
```

Output:

```text
(2+3j)
<class 'complex'>
```

Complex numbers are used in scientific and mathematical applications. They are not commonly needed in standard ETL development.

## 18. Boolean Data Type – bool

Boolean values represent logical states.

There are only two Boolean values:

- `True`
- `False`

Example:

```python
is_active = True
is_deleted = False

print(type(is_active))
```

Output:

```text
<class 'bool'>
```

Applications:
- Checking pipeline status.
- Validating records.
- Checking whether a file exists.
- Controlling conditional execution.

Example:

```python
records_loaded = 1000
expected_records = 1000

is_valid = records_loaded == expected_records

print(is_valid)
```

Output:

```text
True
```

Important: `True` and `False` must begin with capital letters.

## 19. String Data Type – str

A string is a sequence of characters used to represent text.

Strings can be written using:
- Single quotes.
- Double quotes.
- Triple quotes.

Examples:

```python
name = 'Revanth'
company = "GainInsights"

description = """Python is used
for Data Engineering."""

print(name)
print(company)
print(description)
```

Strings are immutable, which means their individual characters cannot be changed in place.

Example:

```python
name = "Python"

# name[0] = "J"  # This raises TypeError

name = "J" + name[1:]

print(name)
```

Output:

```text
Jython
```

This creates a new string and assigns it to the variable.

We will study strings in detail in a separate topic.

## 20. Sequence Data Types

A sequence stores elements in a particular order.

Important sequence types include list, tuple and range.

### 20.1 List

A list is an ordered and mutable collection.

Mutable means its contents can be changed.

Example:

```python
customers = ["Ravi", "Kumar", "Revanth"]

customers.append("Arun")

print(customers)
```

Output:

```text
['Ravi', 'Kumar', 'Revanth', 'Arun']
```

Important properties:
- Ordered.
- Mutable.
- Allows duplicate elements.
- Supports indexing.
- Can contain different data types.

### 20.2 Tuple

A tuple is an ordered and immutable collection.

Example:

```python
employee = ("Revanth", 25, "Data Engineering")

print(employee)
print(type(employee))
```

Output:

```text
('Revanth', 25, 'Data Engineering')
<class 'tuple'>
```

Important properties:
- Ordered.
- Immutable.
- Allows duplicates.
- Supports indexing.

A single-element tuple requires a trailing comma:

```python
value = (10,)
```

### 20.3 Range

The `range()` function produces an immutable sequence of integers.

Example:

```python
numbers = range(1, 6)

print(list(numbers))
```

Output:

```text
[1, 2, 3, 4, 5]
```

Syntax:

```python
range(start, stop, step)
```

The stop value is excluded.

Example:

```python
print(list(range(2, 11, 2)))
```

Output:

```text
[2, 4, 6, 8, 10]
```

Range is commonly used in loops.

## 21. Set Data Types

A set stores unique elements.

### 21.1 Set

Example:

```python
numbers = {10, 20, 20, 30}

print(numbers)
```

Output contains:

```text
{10, 20, 30}
```

Important properties:
- Unique elements.
- Mutable.
- Does not support positional indexing.
- Does not guarantee a particular display order.

Sets are useful for removing duplicates and performing membership checks.

### 21.2 Frozenset

A frozenset is an immutable set.

Example:

```python
numbers = frozenset([10, 20, 30])

print(numbers)
```

Its elements cannot be added or removed after creation.

## 22. Dictionary Data Type – dict

A dictionary stores data as key-value pairs.

Example:

```python
employee = {
    "name": "Revanth",
    "age": 25,
    "department": "Data Engineering"
}

print(employee["name"])
print(employee["age"])
```

Output:

```text
Revanth
25
```

Important properties:
- Stores key-value pairs.
- Keys must be unique.
- Mutable.
- Preserves insertion order.
- Values can be duplicated.
- Keys must be hashable.

Dictionaries are particularly important for processing JSON and API responses.

## 23. None Data Type – NoneType

`None` represents the absence of a value.

Example:

```python
result = None

print(result)
print(type(result))
```

Output:

```text
None
<class 'NoneType'>
```

Common applications:
- Missing values.
- Uninitialized results.
- Functions without an explicit return value.
- Optional configuration settings.

Use `is None` when checking for `None`.

```python
data = None

if data is None:
    print("No data available")
```

## 24. Mutable vs Immutable Data Types

This is an important Python concept.

**Mutable:** An object can be changed after it is created.

**Immutable:** An object cannot be changed after it is created.

| Data type | Mutable / Immutable |
|---|---|
| int | Immutable |
| float | Immutable |
| complex | Immutable |
| bool | Immutable |
| str | Immutable |
| list | Mutable |
| tuple | Immutable |
| range | Immutable |
| set | Mutable |
| frozenset | Immutable |
| dict | Mutable |

Example of mutable data:

```python
numbers = [10, 20, 30]

numbers.append(40)

print(numbers)
```

Example of immutable data:

```python
name = "Python"

name = name + " Programming"

print(name)
```

The original string is not modified. A new string is created and assigned.

## 25. Checking Data Types

Python provides the `type()` function.

Example:

```python
name = "Revanth"
age = 25
salary = 35000.50
is_active = True

print(type(name))
print(type(age))
print(type(salary))
print(type(is_active))
```

Output:

```text
<class 'str'>
<class 'int'>
<class 'float'>
<class 'bool'>
```

## 26. Checking Types Using isinstance()

The `isinstance()` function checks whether an object belongs to a particular type or class.

Example:

```python
age = 25

print(isinstance(age, int))
print(isinstance(age, str))
```

Output:

```text
True
False
```

Unlike a simple exact type comparison, `isinstance()` also considers inheritance.

It is often useful for validating incoming data.

## 27. Variable Identity and Object References

Python variable names refer to objects.

The `id()` function returns an object's identity during its lifetime.

Example:

```python
a = 100
b = a

print(a)
print(b)
print(id(a))
print(id(b))
```

Both names refer to the same integer object in this example.

For mutable objects, two variables can refer to the same object:

```python
a = [1, 2, 3]
b = a

b.append(4)

print(a)
print(b)
```

Output:

```text
[1, 2, 3, 4]
[1, 2, 3, 4]
```

Both names refer to the same list.

## 28. Python Data Types in Data Engineering

### Example 1: Employee record

```python
employee = {
    "employee_id": 101,
    "employee_name": "Revanth",
    "salary": 35000.50,
    "is_active": True
}
```

Different values represent different data types.

### Example 2: Customer records

```python
customer_ids = [101, 102, 103, 104]
```

A list stores multiple customer IDs.

### Example 3: Unique customer IDs

```python
customer_ids = [101, 102, 102, 103]

unique_ids = set(customer_ids)

print(unique_ids)
```

Sets remove duplicate values.

### Example 4: API response

```python
api_response = {
    "customer_id": 101,
    "customer_name": "Revanth",
    "orders": 5,
    "is_active": True
}
```

This dictionary represents a common JSON-style structure.

### Example 5: ETL execution metadata

```python
pipeline_metadata = {
    "pipeline_name": "SALES_ETL",
    "source_table": "OSBSTD",
    "target_table": "CUS_ORD_IVC_FCT",
    "extracted_records": 50000,
    "loaded_records": 48000,
    "status": "Completed"
}
```

This is an example of combining multiple data types in one data structure.

## 29. Common Mistakes

1. Using undefined variables.
2. Confusing uppercase and lowercase variable names.
3. Using Python keywords as variable names.
4. Assuming `"100"` is an integer.
5. Assuming lists and tuples are interchangeable.
6. Trying to modify an immutable object.
7. Assuming sets preserve element order.
8. Assuming dictionary keys can be duplicated.
9. Using `== None` instead of the recommended `is None`.
10. Confusing a single-element tuple with an ordinary parenthesized value.

## 30. Important Interview Questions

1. What is a variable in Python?
2. What is dynamic typing?
3. What are Python identifiers?
4. What are the variable naming rules?
5. What is the difference between mutable and immutable objects?
6. What are Python's built-in data types?
7. What is the difference between int and float?
8. What is a Boolean data type?
9. What is the difference between list and tuple?
10. What is the difference between set and frozenset?
11. What is a dictionary?
12. Can a dictionary contain duplicate keys?
13. What is NoneType?
14. What is the difference between type() and isinstance()?
15. What does id() return?
16. What is variable unpacking?
17. What is dynamic typing versus static typing?
18. Why are dictionaries useful for JSON processing?
19. Why are sets useful in data processing?
20. Which Python data types are mutable?

## 31. Quick Revision

| Concept | Important point |
|---|---|
| Variable | Name referring to a value |
| Assignment | `x = 10` |
| Reassignment | Assigning a new value |
| Dynamic typing | Type determined at runtime |
| int | Whole numbers |
| float | Decimal numbers |
| complex | Complex numbers |
| bool | True or False |
| str | Text |
| list | Ordered, mutable collection |
| tuple | Ordered, immutable collection |
| range | Immutable integer sequence |
| set | Unique elements |
| frozenset | Immutable set |
| dict | Key-value pairs |
| None | Absence of a value |
| type() | Returns object's type |
| isinstance() | Checks type membership |
| id() | Returns object identity |

**End of Topic 01 – Variables and Data Types**
