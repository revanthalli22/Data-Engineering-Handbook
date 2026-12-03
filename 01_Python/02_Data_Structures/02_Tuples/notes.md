# Python Tuples – Complete Reference Notes

## 1. Introduction to Tuples

A tuple is a built-in Python data structure used to store multiple values in a single variable.

A tuple is similar to a list, but the main difference is that a tuple is immutable.

Immutable means that once a tuple is created, its elements cannot be changed, added or removed.

Example:

```python
employee = ("Revanth", 25, "Data Engineering")

print(employee)
```

Output:

```text
('Revanth', 25, 'Data Engineering')
```

Tuples are created using parentheses `()`.

## 2. Why Do We Need Tuples?

Sometimes we need to store multiple related values that should not be modified during program execution.

Examples:
- Employee details.
- Database connection settings.
- Fixed configuration values.
- Latitude and longitude coordinates.
- Table metadata.
- Database query results.

In Data Engineering, tuples can be useful when storing fixed records or returning multiple values from functions.

## 3. Characteristics of Tuples

Python tuples have the following properties:

1. Ordered – Elements maintain their positional order.
2. Immutable – Elements cannot be changed after creation.
3. Allow duplicates – The same value can appear multiple times.
4. Support indexing – Elements can be accessed using positions.
5. Support slicing – Multiple elements can be extracted.
6. Allow different data types – Tuples can contain integers, strings, Boolean values and other objects.
7. Support nesting – Tuples can contain lists, dictionaries and other tuples.
8. Can be used as dictionary keys if all their elements are hashable.

Example:

```python
employee = (101, "Revanth", 35000.50, True)

print(employee)
```

## 4. Creating Tuples

### 4.1 Empty tuple

```python
data = ()

print(data)
print(type(data))
```

Output:

```text
()
<class 'tuple'>
```

### 4.2 Tuple with integers

```python
numbers = (10, 20, 30, 40)

print(numbers)
```

### 4.3 Tuple with strings

```python
employees = ("Ravi", "Kumar", "Revanth")

print(employees)
```

### 4.4 Tuple with mixed data types

```python
employee = (101, "Revanth", 35000.50, True)

print(employee)
```

### 4.5 Tuple with duplicate values

```python
numbers = (10, 20, 20, 30, 10)

print(numbers)
```

Duplicates are allowed.

### 4.6 Creating a tuple using tuple()

The `tuple()` constructor converts an iterable into a tuple.

```python
numbers = tuple([10, 20, 30])

print(numbers)
```

Output:

```text
(10, 20, 30)
```

Converting a string:

```python
characters = tuple("Python")

print(characters)
```

Output:

```text
('P', 'y', 't', 'h', 'o', 'n')
```

## 5. Single-Element Tuple

This is an important Python concept.

To create a tuple containing only one element, we must include a trailing comma.

Correct:

```python
value = (10,)

print(type(value))
```

Output:

```text
<class 'tuple'>
```

Incorrect:

```python
value = (10)

print(type(value))
```

Output:

```text
<class 'int'>
```

Why?

Parentheses alone do not create a tuple. The comma identifies the tuple.

Another example:

```python
name = ("Revanth",)

print(type(name))
```

## 6. Tuple Without Parentheses – Tuple Packing

Python allows tuples to be created without parentheses.

This is called tuple packing.

Example:

```python
employee = "Revanth", 25, "Data Engineering"

print(employee)
print(type(employee))
```

Output:

```text
('Revanth', 25, 'Data Engineering')
<class 'tuple'>
```

The values are automatically packed into a tuple.

## 7. Tuple Indexing

Indexing means accessing an element using its position.

Python indexing starts from zero.

Example:

```python
employees = ("Ravi", "Kumar", "Revanth", "Arun")

print(employees[0])
print(employees[1])
print(employees[2])
print(employees[3])
```

Output:

```text
Ravi
Kumar
Revanth
Arun
```

### Negative indexing

Negative indexing accesses elements from the end.

```python
employees = ("Ravi", "Kumar", "Revanth", "Arun")

print(employees[-1])
print(employees[-2])
```

Output:

```text
Arun
Revanth
```

### IndexError

Accessing a position that does not exist raises `IndexError`.

```python
numbers = (10, 20, 30)

# print(numbers[5])  # IndexError
```

## 8. Tuple Slicing

Slicing extracts a portion of a tuple.

Syntax:

```python
tuple_name[start:stop:step]
```

Where:

- `start`: Starting index, included.
- `stop`: Ending index, excluded.
- `step`: Number of positions to move.

Example:

```python
numbers = (10, 20, 30, 40, 50, 60)

print(numbers[1:4])
```

Output:

```text
(20, 30, 40)
```

### Starting position only

```python
print(numbers[2:])
```

### Ending position only

```python
print(numbers[:3])
```

### Using step

```python
print(numbers[::2])
```

Output:

```text
(10, 30, 50)
```

### Reverse a tuple

```python
print(numbers[::-1])
```

Output:

```text
(60, 50, 40, 30, 20, 10)
```

Slicing returns a new tuple and does not modify the original.

## 9. Tuple Immutability

Immutability is the most important characteristic of tuples.

Once a tuple is created, we cannot modify its individual elements.

Example:

```python
numbers = (10, 20, 30)

# numbers[0] = 100

print(numbers)
```

Uncommenting the update operation raises `TypeError`.

### Why are tuples immutable?

Immutability is useful when:
- Data should remain unchanged.
- A fixed record needs to be represented.
- A hashable collection is required.
- We want to prevent accidental element reassignment.

### Important: A tuple can contain mutable objects

Although the tuple itself is immutable, an object inside it may be mutable.

Example:

```python
data = (10, [20, 30], 40)

data[1].append(50)

print(data)
```

Output:

```text
(10, [20, 30, 50], 40)
```

Explanation:

- The tuple's element references cannot be reassigned.
- The inner list is mutable.
- We can modify the inner list.

However, this is not allowed:

```python
# data[1] = [100, 200]
```

That attempts to replace a tuple element.

## 10. Tuple Packing and Unpacking

### 10.1 Tuple packing

Packing means combining multiple values into one tuple.

```python
employee = "Revanth", 25, "Data Engineering"

print(employee)
```

### 10.2 Tuple unpacking

Unpacking means assigning tuple elements to separate variables.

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

### 10.3 Incorrect unpacking

```python
employee = ("Revanth", 25, "Data Engineering")

# name, age = employee
```

This raises `ValueError` because the number of variables does not match the number of tuple elements.

### 10.4 Extended unpacking using *

Python supports collecting remaining elements with `*`.

```python
numbers = (10, 20, 30, 40, 50)

first, *middle, last = numbers

print(first)
print(middle)
print(last)
```

Output:

```text
10
[20, 30, 40]
50
```

Important: The variable receiving `*` gets a list.

## 11. Tuple Methods

Tuples have only two main built-in methods.

### 11.1 count()

Returns the number of times an element appears.

```python
numbers = (10, 20, 20, 30, 20)

print(numbers.count(20))
```

Output:

```text
3
```

### 11.2 index()

Returns the index of the first matching element.

```python
numbers = (10, 20, 30, 20)

print(numbers.index(20))
```

Output:

```text
1
```

If an element does not exist, `ValueError` is raised.

### Tuple methods summary

| Method | Purpose |
|---|---|
| `count()` | Count occurrences |
| `index()` | Find first matching index |

Tuples do not have `append()`, `extend()`, `insert()`, `remove()` or `sort()` methods.

## 12. Built-in Functions Used with Tuples

Python provides several built-in functions for tuple processing.

| Function | Purpose |
|---|---|
| `len()` | Number of elements |
| `max()` | Maximum element |
| `min()` | Minimum element |
| `sum()` | Sum of numeric elements |
| `sorted()` | Returns a sorted list |
| `tuple()` | Creates a tuple |
| `any()` | True if any element is truthy |
| `all()` | True if all elements are truthy |
| `enumerate()` | Provides index and value pairs |

Example:

```python
numbers = (10, 20, 30, 40)

print(len(numbers))
print(max(numbers))
print(min(numbers))
print(sum(numbers))
```

Output:

```text
4
40
10
100
```

Important: `sorted()` returns a list, not a tuple.

```python
numbers = (40, 10, 30, 20)

result = sorted(numbers)

print(result)
print(type(result))
```

Output:

```text
[10, 20, 30, 40]
<class 'list'>
```

To get a sorted tuple:

```python
result = tuple(sorted(numbers))
```

## 13. Joining Tuples

The `+` operator combines tuples.

```python
a = (10, 20)
b = (30, 40)

result = a + b

print(result)
```

Output:

```text
(10, 20, 30, 40)
```

This creates a new tuple.

## 14. Repeating Tuples

The `*` operator repeats tuple elements.

```python
numbers = (10, 20)

result = numbers * 3

print(result)
```

Output:

```text
(10, 20, 10, 20, 10, 20)
```

## 15. Membership Operators in Tuples

The `in` and `not in` operators check whether a value exists.

```python
employees = ("Ravi", "Kumar", "Revanth")

print("Revanth" in employees)
print("Arun" not in employees)
```

Output:

```text
True
True
```

## 16. Iterating Through Tuples

Iteration means processing elements one by one.

### Using for loop

```python
employees = ("Ravi", "Kumar", "Revanth")

for employee in employees:
    print(employee)
```

### Using while loop

```python
numbers = (10, 20, 30)

index = 0

while index < len(numbers):
    print(numbers[index])
    index += 1
```

### Using enumerate()

```python
employees = ("Ravi", "Kumar", "Revanth")

for index, employee in enumerate(employees):
    print(index, employee)
```

Output:

```text
0 Ravi
1 Kumar
2 Revanth
```

## 17. Nested Tuples

A nested tuple is a tuple containing other tuples.

Example:

```python
employees = (
    ("Revanth", 25),
    ("Ravi", 28),
    ("Kumar", 30)
)

print(employees[0])
print(employees[1][0])
```

Output:

```text
('Revanth', 25)
Ravi
```

Nested tuples can represent grouped records or fixed hierarchical data.

## 18. Converting Tuples into Lists and Lists into Tuples

Although tuples are immutable, we can convert them into lists, modify the list and create a new tuple.

Example:

```python
numbers = (10, 20, 30)

temporary_list = list(numbers)

temporary_list.append(40)

numbers = tuple(temporary_list)

print(numbers)
```

Output:

```text
(10, 20, 30, 40)
```

This does not modify the original tuple. It creates a new tuple.

List to tuple:

```python
numbers = [10, 20, 30]

result = tuple(numbers)

print(result)
```

Tuple to list:

```python
numbers = (10, 20, 30)

result = list(numbers)

print(result)
```

## 19. Tuple as a Dictionary Key

A tuple can be used as a dictionary key if all its elements are hashable.

Example:

```python
location = {
    (13.0827, 80.2707): "Chennai",
    (12.9716, 77.5946): "Bengaluru"
}

print(location[(13.0827, 80.2707)])
```

Output:

```text
Chennai
```

A tuple containing a list cannot be used as a dictionary key because lists are unhashable.

## 20. Difference Between Lists and Tuples

This is one of the most frequently asked Python interview questions.

| Feature | List | Tuple |
|---|---|---|
| Syntax | `[]` | `()` |
| Ordered | Yes | Yes |
| Mutable | Yes | No |
| Duplicates | Allowed | Allowed |
| Indexing | Supported | Supported |
| Slicing | Supported | Supported |
| Add elements | Yes | No |
| Remove elements | Yes | No |
| Methods | Many | Two main methods |
| Dictionary key | No | If all elements are hashable |
| Typical use | Dynamic collections | Fixed collections |

### List example

```python
data = [10, 20, 30]

data[0] = 100

print(data)
```

Output:

```text
[100, 20, 30]
```

### Tuple example

```python
data = (10, 20, 30)

# data[0] = 100  # TypeError

print(data)
```

## 21. Tuple Performance and Memory

Tuples are often more memory-efficient than lists for equivalent collections because tuples do not need to support resizing.

However, do not assume that tuples are always significantly faster in every operation.

Choose the data structure based on the requirement:
- Use lists for collections that need modification.
- Use tuples for fixed collections.

Both provide O(1) positional indexing.

## 22. Tuple Time Complexity

| Operation | Typical time complexity |
|---|---|
| Indexing | O(1) |
| Slicing | O(k), where k is slice length |
| Membership search | O(n) |
| count() | O(n) |
| index() | O(n) |
| Concatenation | O(n + m) |
| Iteration | O(n) |
| len() | O(1) |

Here, n and m represent collection sizes.

## 23. Tuples in Data Engineering

### Example 1: Database connection configuration

```python
database_config = (
    "localhost",
    5432,
    "customer_db",
    "postgres"
)

host, port, database, username = database_config

print(host)
print(port)
print(database)
print(username)
```

This example represents fixed configuration values. Real credentials should be stored securely rather than hardcoded.

### Example 2: Source table metadata

```python
source_table = (
    "PostgreSQL",
    "OSBSTD",
    "customer_orders",
    "Incremental"
)

source, table, description, load_type = source_table

print("Source:", source)
print("Table:", table)
print("Load Type:", load_type)
```

### Example 3: Pipeline execution result

```python
pipeline_result = (
    "SALES_ETL",
    50000,
    48000,
    "Completed"
)

pipeline_name, extracted, loaded, status = pipeline_result

failed = extracted - loaded

print("Pipeline:", pipeline_name)
print("Extracted:", extracted)
print("Loaded:", loaded)
print("Failed:", failed)
print("Status:", status)
```

### Example 4: Database query result

```python
query_result = [
    (101, "Revanth", 2500),
    (102, "Ravi", 3500),
    (103, "Kumar", 4500)
]

for row in query_result:
    customer_id, name, amount = row

    print(customer_id, name, amount)
```

Database libraries commonly return query rows as tuples or tuple-like objects, depending on the driver and cursor configuration.

### Example 5: Coordinates

```python
coordinates = (13.0827, 80.2707)

latitude, longitude = coordinates

print("Latitude:", latitude)
print("Longitude:", longitude)
```

### Example 6: Multiple return values

```python
def calculate_records(extracted, loaded):

    failed = extracted - loaded

    return extracted, loaded, failed


result = calculate_records(50000, 48000)

print(result)
```

Output:

```text
(50000, 48000, 2000)
```

The function returns multiple values packed into a tuple.

## 24. Common Mistakes

1. Forgetting the trailing comma when creating a single-element tuple.
2. Assuming parentheses alone create a tuple.
3. Trying to modify tuple elements.
4. Trying to use append() on a tuple.
5. Confusing tuple packing and unpacking.
6. Unpacking a different number of elements than expected.
7. Assuming sorted() returns a tuple.
8. Assuming a tuple containing a list is completely immutable at every nested level.
9. Assuming every tuple can be a dictionary key.
10. Confusing tuple immutability with immutability of nested objects.

## 25. Important Interview Questions with Answers

### Q1. What is a tuple in Python?

**Answer:** A tuple is an ordered, immutable collection that can store multiple elements and allows duplicates.

```python
data = (10, 20, 30)
```

### Q2. What is the main difference between a list and a tuple?

**Answer:** Lists are mutable, while tuples are immutable.

### Q3. How do you create a single-element tuple?

**Answer:** Use a trailing comma.

```python
value = (10,)
```

### Q4. Can tuples contain duplicate elements?

**Answer:** Yes.

```python
data = (10, 20, 20, 30)
```

### Q5. Can we modify a tuple?

**Answer:** No. We cannot reassign its elements after creation. However, mutable objects inside a tuple may be modified.

### Q6. What is tuple packing?

**Answer:** Combining multiple values into a tuple.

```python
employee = "Revanth", 25, "Data Engineering"
```

### Q7. What is tuple unpacking?

**Answer:** Assigning tuple elements to separate variables.

```python
employee = ("Revanth", 25)

name, age = employee
```

### Q8. How many main methods do tuples have?

**Answer:** Two: `count()` and `index()`.

### Q9. Can tuples be used as dictionary keys?

**Answer:** Yes, if every element inside the tuple is hashable.

### Q10. What is the difference between count() and index()?

**Answer:** `count()` returns the number of occurrences, whereas `index()` returns the first matching position.

### Q11. Does sorted() return a tuple?

**Answer:** No. It returns a list.

### Q12. Can a tuple contain a list?

**Answer:** Yes. However, the nested list remains mutable.

### Q13. What is the time complexity of tuple indexing?

**Answer:** O(1).

### Q14. Can a tuple be converted into a list?

**Answer:** Yes, using `list()`.

### Q15. Why are tuples useful in Data Engineering?

**Answer:** They are useful for fixed configuration values, database query results, metadata records and returning multiple values from functions.

## 26. Quick Revision

| Concept | Important point |
|---|---|
| Tuple syntax | `()` |
| Empty tuple | `()` |
| Single-element tuple | `(10,)` |
| Ordered | Yes |
| Mutable | No |
| Duplicates | Allowed |
| Indexing | Starts at 0 |
| Negative indexing | Starts at -1 |
| Slicing | `tuple[start:stop:step]` |
| Packing | Combining values |
| Unpacking | Assigning values to variables |
| count() | Count occurrences |
| index() | Find first matching position |
| len() | Number of elements |
| sorted() | Returns a list |
| tuple() | Converts iterable to tuple |
| Dictionary key | Allowed if all elements are hashable |

**End of Topic 02 – Python Tuples**
