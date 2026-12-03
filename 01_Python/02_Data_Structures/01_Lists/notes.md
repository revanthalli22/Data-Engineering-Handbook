# Python Lists – Complete Reference Notes

## 1. Introduction to Lists

A list is a built-in Python data structure used to store multiple values in a single variable.

Instead of creating separate variables for every customer, employee or product, we can store multiple values in one list.

Example:

```python
customer1 = "Ravi"
customer2 = "Kumar"
customer3 = "Revanth"
```

Instead of creating separate variables, we can use:

```python
customers = ["Ravi", "Kumar", "Revanth"]
```

A list is useful when we need to store and process multiple values together.

## 2. Why Do We Need Lists?

In Data Engineering, we frequently process multiple records.

Examples:
- List of customer IDs.
- List of product names.
- List of source tables.
- List of columns.
- List of file paths.
- List of failed records.

Lists allow us to store, access, update and process these values efficiently.

## 3. Characteristics of Lists

Python lists have the following properties:

1. Ordered – Elements maintain their positional order.
2. Mutable – Elements can be changed after creation.
3. Allow duplicates – The same value can appear multiple times.
4. Support indexing – Elements can be accessed using positions.
5. Support slicing – Multiple elements can be extracted.
6. Allow different data types – A list can contain integers, strings, Boolean values and other objects.
7. Can contain nested collections – Lists can contain other lists or dictionaries.

Example:

```python
data = [101, "Revanth", 35000.50, True, 101]

print(data)
```

## 4. Creating Lists

Lists are created using square brackets `[]`.

### 4.1 Empty list

```python
customers = []

print(customers)
print(type(customers))
```

Output:

```text
[]
<class 'list'>
```

### 4.2 List with integers

```python
numbers = [10, 20, 30, 40]

print(numbers)
```

### 4.3 List with strings

```python
employees = ["Ravi", "Kumar", "Revanth"]

print(employees)
```

### 4.4 List with mixed data types

```python
employee = [101, "Revanth", 35000.50, True]

print(employee)
```

### 4.5 List with duplicate values

```python
numbers = [10, 20, 20, 30, 10]

print(numbers)
```

Duplicates are allowed.

### 4.6 List using list() constructor

We can also create a list using the `list()` function.

```python
numbers = list((10, 20, 30))

print(numbers)
```

Output:

```text
[10, 20, 30]
```

We can convert other iterables into lists.

```python
text = "Python"

characters = list(text)

print(characters)
```

Output:

```text
['P', 'y', 't', 'h', 'o', 'n']
```

## 5. List Indexing

Indexing means accessing an element using its position.

Python indexing starts from zero.

Example:

```python
customers = ["Ravi", "Kumar", "Revanth", "Arun"]

print(customers[0])
print(customers[1])
print(customers[2])
print(customers[3])
```

Output:

```text
Ravi
Kumar
Revanth
Arun
```

Index positions:

| Element | Positive index | Negative index |
|---|---:|---:|
| Ravi | 0 | -4 |
| Kumar | 1 | -3 |
| Revanth | 2 | -2 |
| Arun | 3 | -1 |

### Negative indexing

Negative indexing accesses elements from the end.

```python
customers = ["Ravi", "Kumar", "Revanth", "Arun"]

print(customers[-1])
print(customers[-2])
```

Output:

```text
Arun
Revanth
```

### IndexError

Accessing an index that does not exist raises `IndexError`.

```python
numbers = [10, 20, 30]

# print(numbers[5])  # IndexError
```

## 6. List Slicing

Slicing extracts a portion of a list.

Syntax:

```python
list_name[start:stop:step]
```

Where:

- `start`: Starting index, included.
- `stop`: Ending index, excluded.
- `step`: Number of positions to move between elements.

Example:

```python
numbers = [10, 20, 30, 40, 50, 60]

print(numbers[1:4])
```

Output:

```text
[20, 30, 40]
```

### 6.1 Starting position only

```python
print(numbers[2:])
```

Output:

```text
[30, 40, 50, 60]
```

### 6.2 Ending position only

```python
print(numbers[:3])
```

Output:

```text
[10, 20, 30]
```

### 6.3 Full list

```python
print(numbers[:])
```

### 6.4 Using step

```python
print(numbers[::2])
```

Output:

```text
[10, 30, 50]
```

### 6.5 Reverse a list

```python
print(numbers[::-1])
```

Output:

```text
[60, 50, 40, 30, 20, 10]
```

Important: Slicing normally returns a new list. It does not modify the original list.

## 7. Updating List Elements

Lists are mutable, so their elements can be changed.

Example:

```python
customers = ["Ravi", "Kumar", "Revanth"]

customers[1] = "Arun"

print(customers)
```

Output:

```text
['Ravi', 'Arun', 'Revanth']
```

### Updating multiple elements using slicing

```python
numbers = [10, 20, 30, 40]

numbers[1:3] = [200, 300]

print(numbers)
```

Output:

```text
[10, 200, 300, 40]
```

## 8. Adding Elements to a List

Python provides several methods to add elements.

### 8.1 append()

`append()` adds one element to the end of a list.

```python
numbers = [10, 20, 30]

numbers.append(40)

print(numbers)
```

Output:

```text
[10, 20, 30, 40]
```

Appending a list adds it as one nested element:

```python
numbers = [10, 20]

numbers.append([30, 40])

print(numbers)
```

Output:

```text
[10, 20, [30, 40]]
```

### 8.2 extend()

`extend()` adds elements from an iterable individually.

```python
numbers = [10, 20]

numbers.extend([30, 40])

print(numbers)
```

Output:

```text
[10, 20, 30, 40]
```

### append() vs extend()

| append() | extend() |
|---|---|
| Adds one object | Adds elements from an iterable |
| Can add a list as a nested element | Adds the iterable's elements individually |
| One argument | One iterable argument |

### 8.3 insert()

`insert()` adds an element at a specified position.

Syntax:

```python
list.insert(index, value)
```

Example:

```python
numbers = [10, 20, 40]

numbers.insert(2, 30)

print(numbers)
```

Output:

```text
[10, 20, 30, 40]
```

## 9. Removing Elements from a List

### 9.1 remove()

Removes the first matching value.

```python
numbers = [10, 20, 30, 20]

numbers.remove(20)

print(numbers)
```

Output:

```text
[10, 30, 20]
```

If the value does not exist, `ValueError` is raised.

### 9.2 pop()

Removes and returns an element.

```python
numbers = [10, 20, 30]

removed = numbers.pop()

print(removed)
print(numbers)
```

Output:

```text
30
[10, 20]
```

We can also provide an index:

```python
numbers = [10, 20, 30]

removed = numbers.pop(1)

print(removed)
print(numbers)
```

Output:

```text
20
[10, 30]
```

### 9.3 del keyword

The `del` keyword deletes an element or slice.

```python
numbers = [10, 20, 30, 40]

del numbers[1]

print(numbers)
```

Output:

```text
[10, 30, 40]
```

Deleting multiple elements:

```python
del numbers[1:3]
```

### 9.4 clear()

Removes all elements but keeps the list object.

```python
numbers = [10, 20, 30]

numbers.clear()

print(numbers)
```

Output:

```text
[]
```

### Comparison

| Operation | Purpose |
|---|---|
| `remove(value)` | Removes first matching value |
| `pop(index)` | Removes and returns an element |
| `pop()` | Removes and returns last element |
| `del` | Deletes element or slice |
| `clear()` | Removes all elements |

## 10. Searching in Lists

### 10.1 in operator

Checks whether an element exists.

```python
customers = ["Ravi", "Kumar", "Revanth"]

print("Revanth" in customers)
print("Arun" in customers)
```

Output:

```text
True
False
```

### 10.2 index()

Returns the index of the first matching value.

```python
numbers = [10, 20, 30, 20]

print(numbers.index(20))
```

Output:

```text
1
```

If the value is not found, `ValueError` is raised.

### 10.3 count()

Returns how many times an element occurs.

```python
numbers = [10, 20, 20, 30, 20]

print(numbers.count(20))
```

Output:

```text
3
```

## 11. Sorting Lists

### 11.1 sort()

Sorts the original list in ascending order.

```python
numbers = [40, 10, 30, 20]

numbers.sort()

print(numbers)
```

Output:

```text
[10, 20, 30, 40]
```

### Descending order

```python
numbers.sort(reverse=True)

print(numbers)
```

### Sorting strings

```python
names = ["Revanth", "Arun", "Kumar"]

names.sort()

print(names)
```

### 11.2 sorted()

`sorted()` returns a new sorted list without modifying the original.

```python
numbers = [40, 10, 30, 20]

result = sorted(numbers)

print("Original:", numbers)
print("Sorted:", result)
```

Output:

```text
Original: [40, 10, 30, 20]
Sorted: [10, 20, 30, 40]
```

### sort() vs sorted()

| sort() | sorted() |
|---|---|
| List method | Built-in function |
| Changes original list | Returns a new sorted list |
| Returns None | Returns sorted list |

## 12. Reversing Lists

### reverse()

Reverses the original list in place.

```python
numbers = [10, 20, 30]

numbers.reverse()

print(numbers)
```

Output:

```text
[30, 20, 10]
```

### Slicing

```python
numbers = [10, 20, 30]

result = numbers[::-1]

print(result)
```

This creates a reversed copy.

## 13. Copying Lists

Python supports shallow copying.

### 13.1 Using copy()

```python
original = [10, 20, 30]

copied = original.copy()

copied.append(40)

print(original)
print(copied)
```

Output:

```text
[10, 20, 30]
[10, 20, 30, 40]
```

### 13.2 Using slicing

```python
copied = original[:]
```

### 13.3 Using list()

```python
copied = list(original)
```

### 13.4 Direct assignment vs copying

Important difference:

```python
a = [10, 20, 30]
b = a

b.append(40)

print(a)
print(b)
```

Output:

```text
[10, 20, 30, 40]
[10, 20, 30, 40]
```

Both variables refer to the same list.

When you need an independent outer list, use `copy()`, slicing or `list()`.

## 14. Shallow Copy vs Deep Copy

A shallow copy creates a new outer list but retains references to nested objects.

Example:

```python
import copy

original = [[10, 20], [30, 40]]

shallow = original.copy()

shallow[0].append(99)

print(original)
print(shallow)
```

Output:

```text
[[10, 20, 99], [30, 40]]
[[10, 20, 99], [30, 40]]
```

The nested list is shared.

A deep copy recursively copies nested objects.

```python
original = [[10, 20], [30, 40]]

deep = copy.deepcopy(original)

deep[0].append(99)

print(original)
print(deep)
```

Output:

```text
[[10, 20], [30, 40]]
[[10, 20, 99], [30, 40]]
```

## 15. Iterating Through Lists

Iteration means processing elements one by one.

### 15.1 Using for loop

```python
customers = ["Ravi", "Kumar", "Revanth"]

for customer in customers:
    print(customer)
```

### 15.2 Using while loop

```python
numbers = [10, 20, 30]

index = 0

while index < len(numbers):
    print(numbers[index])
    index += 1
```

### 15.3 Using enumerate()

`enumerate()` provides both index and value.

```python
customers = ["Ravi", "Kumar", "Revanth"]

for index, customer in enumerate(customers):
    print(index, customer)
```

Output:

```text
0 Ravi
1 Kumar
2 Revanth
```

### 15.4 Using len()

`len()` returns the number of elements.

```python
numbers = [10, 20, 30]

print(len(numbers))
```

Output:

```text
3
```

## 16. Built-in Functions Used with Lists

| Function | Purpose |
|---|---|
| `len()` | Number of elements |
| `max()` | Maximum element |
| `min()` | Minimum element |
| `sum()` | Sum of numeric elements |
| `sorted()` | Returns sorted list |
| `list()` | Creates a list |
| `any()` | True if any element is truthy |
| `all()` | True if all elements are truthy |
| `enumerate()` | Returns index and element pairs |

Example:

```python
numbers = [10, 20, 30, 40]

print(len(numbers))
print(max(numbers))
print(min(numbers))
print(sum(numbers))
print(any(numbers))
print(all(numbers))
```

Output:

```text
4
40
10
100
True
True
```

## 17. List Concatenation and Repetition

### Concatenation

The `+` operator joins lists.

```python
a = [10, 20]
b = [30, 40]

result = a + b

print(result)
```

Output:

```text
[10, 20, 30, 40]
```

### Repetition

The `*` operator repeats list elements.

```python
numbers = [1, 2]

print(numbers * 3)
```

Output:

```text
[1, 2, 1, 2, 1, 2]
```

Be careful with repetition of nested mutable elements:

```python
rows = [[]] * 3

rows[0].append(10)

print(rows)
```

Output:

```text
[[10], [10], [10]]
```

All three positions refer to the same inner list.

A safer alternative:

```python
rows = [[] for _ in range(3)]
```

## 18. Nested Lists

A nested list is a list containing other lists.

Example:

```python
matrix = [
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
]

print(matrix[0])
print(matrix[1][2])
```

Output:

```text
[1, 2, 3]
6
```

Nested lists are useful for representing tabular or grouped data, although dictionaries and DataFrames may be more suitable for real-world records.

## 19. List Methods – Complete Revision Table

| Method | Purpose |
|---|---|
| `append()` | Add one element |
| `extend()` | Add elements from iterable |
| `insert()` | Insert at a position |
| `remove()` | Remove first matching value |
| `pop()` | Remove and return element |
| `clear()` | Remove all elements |
| `index()` | Find first matching index |
| `count()` | Count occurrences |
| `sort()` | Sort original list |
| `reverse()` | Reverse original list |
| `copy()` | Shallow copy |

## 20. List Time Complexity

For a Python list, common operations have these typical time complexities:

| Operation | Average time complexity |
|---|---|
| Indexing | O(1) |
| Append | O(1) amortized |
| Pop from end | O(1) |
| Insert at beginning | O(n) |
| Remove by value | O(n) |
| Search using in | O(n) |
| Count | O(n) |
| Sorting | O(n log n) |
| Copy | O(n) |

O(1) means approximately constant time.

O(n) means time grows proportionally with the number of elements.

O(n log n) describes the typical complexity of Python's sorting algorithm.

## 21. Lists in Data Engineering

### Example 1: Customer IDs

```python
customer_ids = [101, 102, 103, 104]

for customer_id in customer_ids:
    print(customer_id)
```

### Example 2: Source tables

```python
source_tables = [
    "OSBSTD",
    "OOLINE",
    "MITSTA",
    "FGLEDG"
]

for table in source_tables:
    print("Processing:", table)
```

### Example 3: Pipeline record counts

```python
record_counts = [1000, 2000, 3000, 4000]

total_records = sum(record_counts)

print("Total records:", total_records)
```

### Example 4: Duplicate customer IDs

```python
customer_ids = [101, 102, 102, 103, 103]

unique_ids = list(set(customer_ids))

print(unique_ids)
```

Note: This removes duplicates but does not guarantee the original order. To preserve order:

```python
unique_ids = list(dict.fromkeys(customer_ids))

print(unique_ids)
```

### Example 5: Required column validation

```python
required_columns = [
    "customer_id",
    "customer_name",
    "email"
]

actual_columns = [
    "customer_id",
    "customer_name",
    "email",
    "city"
]

missing_columns = []

for column in required_columns:
    if column not in actual_columns:
        missing_columns.append(column)

print("Missing columns:", missing_columns)
```

### Example 6: Failed records

```python
failed_records = [
    {"customer_id": 101, "reason": "Missing email"},
    {"customer_id": 102, "reason": "Invalid amount"}
]

for record in failed_records:
    print(record)
```

## 22. Common Mistakes

1. Using an invalid index.
2. Forgetting that indexing starts at zero.
3. Confusing append() and extend().
4. Assuming remove() removes all matching values.
5. Confusing pop() and remove().
6. Assuming sort() returns a new list.
7. Forgetting that reverse() modifies the original list.
8. Using direct assignment when an independent copy is required.
9. Ignoring nested references during shallow copying.
10. Modifying a list while iterating over it without understanding the consequences.
11. Assuming set conversion preserves order.
12. Using lists for very large numerical calculations when array or DataFrame libraries may be more appropriate.

## 23. Important Interview Questions with Answers

### Q1. What is a list in Python?

**Answer:** A list is an ordered, mutable collection that stores multiple elements and allows duplicates.

```python
numbers = [10, 20, 30]
```

### Q2. Are lists mutable or immutable?

**Answer:** Lists are mutable. We can modify their elements after creation.

```python
numbers = [10, 20, 30]
numbers[0] = 100

print(numbers)
```

Output:

```text
[100, 20, 30]
```

### Q3. What is the difference between append() and extend()?

**Answer:** `append()` adds one object, whereas `extend()` adds elements from an iterable.

```python
a = [1, 2]
a.append([3, 4])
print(a)

b = [1, 2]
b.extend([3, 4])
print(b)
```

Output:

```text
[1, 2, [3, 4]]
[1, 2, 3, 4]
```

### Q4. What is the difference between remove() and pop()?

**Answer:** `remove()` removes a specified value. `pop()` removes an element by index and returns it.

### Q5. What is list slicing?

**Answer:** Slicing extracts a portion of a list using start, stop and step.

```python
numbers = [10, 20, 30, 40, 50]
print(numbers[1:4])
```

Output:

```text
[20, 30, 40]
```

### Q6. What is the difference between sort() and sorted()?

**Answer:** `sort()` modifies the original list and returns None. `sorted()` returns a new sorted list.

### Q7. What is negative indexing?

**Answer:** Negative indexing accesses elements from the end of the list. `-1` represents the last element.

### Q8. How do you remove duplicates from a list?

**Answer:**

```python
numbers = [10, 20, 20, 30]

unique = list(set(numbers))

print(unique)
```

For order preservation:

```python
unique = list(dict.fromkeys(numbers))
```

### Q9. What is the difference between a shallow copy and a deep copy?

**Answer:** A shallow copy creates a new outer list but shares nested objects. A deep copy recursively copies nested objects.

### Q10. What is the time complexity of list indexing?

**Answer:** O(1), because Python lists support direct positional access.

### Q11. How do you find the length of a list?

**Answer:**

```python
numbers = [10, 20, 30]

print(len(numbers))
```

Output: `3`

### Q12. How do you reverse a list?

**Answer:**

```python
numbers = [10, 20, 30]

numbers.reverse()

print(numbers)
```

Output:

```text
[30, 20, 10]
```

### Q13. Can a Python list contain different data types?

**Answer:** Yes.

```python
data = [101, "Revanth", 35000.50, True]
```

### Q14. Can a list contain another list?

**Answer:** Yes. Such a structure is called a nested list.

### Q15. Why are lists useful in Data Engineering?

**Answer:** Lists are useful for storing table names, column names, customer IDs, file paths, validation results and collections of records.

## 24. Quick Revision

- List syntax: `[]`
- Ordered: Yes.
- Mutable: Yes.
- Duplicates: Allowed.
- Indexing: Starts at zero.
- Negative indexing: Starts at -1 from the end.
- Slicing: `list[start:stop:step]`
- Add one item: `append()`
- Add multiple items: `extend()`
- Insert at position: `insert()`
- Remove value: `remove()`
- Remove by index: `pop()`
- Remove everything: `clear()`
- Search: `in`
- Find index: `index()`
- Count: `count()`
- Sort original: `sort()`
- Return sorted copy: `sorted()`
- Reverse: `reverse()`
- Copy: `copy()`
- Length: `len()`

**End of Topic 01 – Python Lists**
