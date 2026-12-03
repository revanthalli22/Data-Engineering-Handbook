# Python Sets – Complete Beginner Notes

## 1. What is a Set?

A **set** is a built-in Python data structure used to store multiple values.

The important feature of a set is that it stores **unique elements**. Duplicate values are automatically removed.

### Example

```python
numbers = {10, 20, 30, 20, 10}

print(numbers)
```

Output (order may vary):

```text
{10, 20, 30}
```

The duplicate values `10` and `20` are stored only once.

### Real-world example

Imagine a source system sends these customer IDs:

```python
customer_ids = [101, 102, 103, 101, 102, 104]
```

If we need only unique customer IDs, we can convert the list into a set:

```python
unique_customer_ids = set(customer_ids)

print(unique_customer_ids)
```

Output (order may vary):

```text
{101, 102, 103, 104}
```

---

## 2. Important Characteristics of Sets

| Characteristic | Explanation |
|---|---|
| Unique elements | Duplicate values are removed |
| Unordered | Elements do not have a guaranteed position |
| Mutable | We can add and remove elements |
| No indexing | We cannot access elements using positions |
| No slicing | We cannot slice a set |
| Hashable elements | Elements must be hashable, such as integers, strings and tuples containing hashable elements |
| Mixed data types | A set can contain different hashable data types |

Example:

```python
my_set = {10, "Python", 25.5, True}

print(my_set)
```

Output (order may vary):

```text
{10, 'Python', 25.5, True}
```

**Important:** `True` and `1` compare equal in Python, so they cannot exist as separate elements in the same set.

---

## 3. Creating Sets

### 3.1 Create a set using curly braces

```python
numbers = {10, 20, 30, 40}

print(numbers)
print(type(numbers))
```

Output:

```text
{10, 20, 30, 40}
<class 'set'>
```

### 3.2 Create an empty set

Use `set()` to create an empty set.

```python
empty_set = set()

print(empty_set)
print(type(empty_set))
```

Output:

```text
set()
<class 'set'>
```

**Common mistake:**

```python
empty_set = {}

print(type(empty_set))
```

Output:

```text
<class 'dict'>
```

`{}` creates an empty dictionary, not an empty set.

### 3.3 Create a set from a list

```python
numbers = [10, 20, 30, 20, 10]

unique_numbers = set(numbers)

print(unique_numbers)
```

Output (order may vary):

```text
{10, 20, 30}
```

### 3.4 Create a set from a string

```python
word = "python"

letters = set(word)

print(letters)
```

Output (order may vary):

```text
{'p', 'y', 't', 'h', 'o', 'n'}
```

Each unique character becomes an element.

---

## 4. Accessing Set Elements

Sets do not support indexing because they are unordered.

Incorrect:

```python
numbers = {10, 20, 30}

print(numbers[0])
```

This raises:

```text
TypeError: 'set' object is not subscriptable
```

### Correct approach: Use a loop

```python
numbers = {10, 20, 30}

for number in numbers:
    print(number)
```

Output (iteration order may vary):

```text
10
20
30
```

### Convert a set into a list when positional access is needed

```python
numbers = {10, 20, 30}

number_list = list(numbers)

print(number_list[0])
```

Output:

```text
The first element of the resulting list
```

The actual value depends on the set's iteration order. Do not rely on a particular position.

---

## 5. Adding Elements

### 5.1 `add()`

Adds one element to a set.

Syntax:

```python
set_name.add(value)
```

Example:

```python
numbers = {10, 20, 30}

numbers.add(40)

print(numbers)
```

Output (order may vary):

```text
{10, 20, 30, 40}
```

Adding an existing element does not create a duplicate.

```python
numbers = {10, 20, 30}

numbers.add(20)

print(numbers)
```

Output (order may vary):

```text
{10, 20, 30}
```

### 5.2 `update()`

Adds multiple elements from an iterable.

```python
numbers = {10, 20}

numbers.update([30, 40, 50])

print(numbers)
```

Output (order may vary):

```text
{10, 20, 30, 40, 50}
```

You can also update using another set:

```python
a = {1, 2}
b = {3, 4}

a.update(b)

print(a)
```

Output:

```text
{1, 2, 3, 4}
```

**Difference:**

- `add()` adds one element.
- `update()` adds elements from an iterable.

---

## 6. Removing Elements

Python provides several methods for removing elements.

### 6.1 `remove()`

Removes a specified element.

```python
numbers = {10, 20, 30}

numbers.remove(20)

print(numbers)
```

Output (order may vary):

```text
{10, 30}
```

If the element does not exist, `remove()` raises a `KeyError`.

```python
numbers = {10, 20, 30}

numbers.remove(50)
```

Error:

```text
KeyError: 50
```

### 6.2 `discard()`

Removes an element if it exists. If it does not exist, no error is raised.

```python
numbers = {10, 20, 30}

numbers.discard(20)
numbers.discard(50)

print(numbers)
```

Output (order may vary):

```text
{10, 30}
```

### 6.3 `pop()`

Removes and returns an arbitrary element from the set.

```python
numbers = {10, 20, 30}

removed_value = numbers.pop()

print("Removed:", removed_value)
print("Remaining:", numbers)
```

The removed value is not predictable because sets are unordered.

### 6.4 `clear()`

Removes all elements.

```python
numbers = {10, 20, 30}

numbers.clear()

print(numbers)
```

Output:

```text
set()
```

### Difference between removal methods

| Method | Behaviour | If element is missing |
|---|---|---|
| `remove(x)` | Removes `x` | Raises `KeyError` |
| `discard(x)` | Removes `x` if present | No error |
| `pop()` | Removes an arbitrary element | Raises `KeyError` if empty |
| `clear()` | Removes all elements | No error |

**Practical tip:** Use `discard()` when you want to remove a value without checking whether it exists first.

---

## 7. Checking Membership

Use the `in` and `not in` operators to check whether an element exists.

```python
customer_ids = {101, 102, 103, 104}

print(102 in customer_ids)
print(200 in customer_ids)
print(200 not in customer_ids)
```

Output:

```text
True
False
True
```

### Data Engineering example

```python
processed_ids = {1001, 1002, 1003}

new_customer_id = 1004

if new_customer_id not in processed_ids:
    print("New customer record")
else:
    print("Customer already processed")
```

Output:

```text
New customer record
```

---

## 8. Set Operations

Set operations are among the most important features of Python sets.

Consider two sets:

```python
A = {1, 2, 3, 4}
B = {3, 4, 5, 6}
```

### 8.1 Union – Combine Both Sets

Union returns all unique elements from both sets.

Operator: `|`

Method: `union()`

```python
A = {1, 2, 3, 4}
B = {3, 4, 5, 6}

result = A | B

print(result)
```

Output:

```text
{1, 2, 3, 4, 5, 6}
```

Using the method:

```python
result = A.union(B)

print(result)
```

Output:

```text
{1, 2, 3, 4, 5, 6}
```

### 8.2 Intersection – Common Elements

Intersection returns elements that exist in both sets.

Operator: `&`

Method: `intersection()`

```python
A = {1, 2, 3, 4}
B = {3, 4, 5, 6}

result = A & B

print(result)
```

Output:

```text
{3, 4}
```

### 8.3 Difference – Elements in One Set Only

Difference returns elements that exist in the first set but not in the second.

Operator: `-`

Method: `difference()`

```python
A = {1, 2, 3, 4}
B = {3, 4, 5, 6}

print(A - B)
print(B - A)
```

Output:

```text
{1, 2}
{5, 6}
```

**Important:** Difference is directional. `A - B` and `B - A` can produce different results.

### 8.4 Symmetric Difference – Elements That Are Not Common

Returns elements that exist in either set, but not in both.

Operator: `^`

Method: `symmetric_difference()`

```python
A = {1, 2, 3, 4}
B = {3, 4, 5, 6}

result = A ^ B

print(result)
```

Output:

```text
{1, 2, 5, 6}
```

### Quick comparison

| Operation | Meaning | Result for A and B |
|---|---|---|
| `A \| B` | All unique elements | `{1, 2, 3, 4, 5, 6}` |
| `A & B` | Common elements | `{3, 4}` |
| `A - B` | Only in A | `{1, 2}` |
| `B - A` | Only in B | `{5, 6}` |
| `A ^ B` | Not common | `{1, 2, 5, 6}` |

---

## 9. Subset and Superset

### 9.1 Subset

A set is a subset of another set if every element in the first set is also present in the second set.

Operator: `<=`

Method: `issubset()`

```python
A = {1, 2}
B = {1, 2, 3, 4}

print(A <= B)
print(A.issubset(B))
```

Output:

```text
True
True
```

### 9.2 Proper subset

A is a proper subset of B if all elements of A are in B and A is not equal to B.

Operator: `<`

```python
A = {1, 2}
B = {1, 2, 3}

print(A < B)
```

Output:

```text
True
```

### 9.3 Superset

A set is a superset if it contains every element of another set.

Operator: `>=`

Method: `issuperset()`

```python
A = {1, 2, 3, 4}
B = {1, 2}

print(A >= B)
print(A.issuperset(B))
```

Output:

```text
True
True
```

### 9.4 Disjoint Sets

Two sets are disjoint if they have no common elements.

Method: `isdisjoint()`

```python
A = {1, 2, 3}
B = {4, 5, 6}

print(A.isdisjoint(B))
```

Output:

```text
True
```

---

## 10. Useful Built-in Functions

```python
numbers = {10, 20, 30, 40}
```

| Function | Purpose | Example result |
|---|---|---|
| `len()` | Number of elements | `len(numbers)` → `4` |
| `min()` | Smallest element | `min(numbers)` → `10` |
| `max()` | Largest element | `max(numbers)` → `40` |
| `sum()` | Sum of numeric elements | `sum(numbers)` → `100` |
| `sorted()` | Returns a sorted list | `sorted(numbers)` → `[10, 20, 30, 40]` |
| `any()` | True if at least one element is truthy | `any({0, 1})` → `True` |
| `all()` | True if every element is truthy | `all({1, 2})` → `True` |

Important: `sorted()` does not return a set. It returns a list.

```python
numbers = {40, 10, 30, 20}

result = sorted(numbers)

print(result)
print(type(result))
```

Output:

```text
[10, 20, 30, 40]
<class 'list'>
```

---

## 11. Iterating Through a Set

Use a `for` loop to process every element.

```python
languages = {"Python", "SQL", "PySpark"}

for language in languages:
    print(language)
```

Output: The three language names, in no guaranteed order.

### Convert to a sorted list for predictable display

```python
languages = {"Python", "SQL", "PySpark"}

for language in sorted(languages):
    print(language)
```

Output:

```text
PySpark
Python
SQL
```

---

## 12. Set Comprehension – Introduction

A set comprehension creates a new set using a compact expression.

Syntax:

```python
{expression for item in iterable}
```

Example:

```python
numbers = [1, 2, 2, 3, 4, 4, 5]

squares = {number ** 2 for number in numbers}

print(squares)
```

Output:

```text
{1, 4, 9, 16, 25}
```

Duplicate square values are automatically removed.

We will study comprehensions in detail in the separate `06_Comprehensions` module.

---

## 13. Frozenset

A `frozenset` is an immutable version of a set.

This means:
- Elements must be unique.
- Elements cannot be added or removed after creation.
- Set operations such as union and intersection are supported.
- A frozenset can be used as a dictionary key because it is hashable.

Example:

```python
numbers = frozenset([10, 20, 30, 20])

print(numbers)
print(type(numbers))
```

Output (order may vary):

```text
frozenset({10, 20, 30})
<class 'frozenset'>
```

This is not allowed:

```python
numbers.add(40)
```

It raises:

```text
AttributeError
```

---

## 14. List vs Tuple vs Set

| Feature | List | Tuple | Set |
|---|---|---|---|
| Syntax | `[ ]` | `( )` | `{ }` |
| Ordered | Yes | Yes | No guaranteed order |
| Mutable | Yes | No | Yes |
| Duplicates | Allowed | Allowed | Not retained |
| Indexing | Yes | Yes | No |
| Slicing | Yes | Yes | No |
| Main use | Collection that changes | Fixed collection | Unique values and set operations |

Example:

```python
my_list = [10, 20, 20]
my_tuple = (10, 20, 20)
my_set = {10, 20, 20}

print(my_list)
print(my_tuple)
print(my_set)
```

Output:

```text
[10, 20, 20]
(10, 20, 20)
{10, 20}
```

---

## 15. Data Engineering Use Cases

### 15.1 Find unique customer IDs

A source file may contain duplicate customer IDs.

```python
customer_ids = [101, 102, 101, 103, 102, 104]

unique_ids = set(customer_ids)

print(unique_ids)
```

Output (order may vary):

```text
{101, 102, 103, 104}
```

### 15.2 Compare source and target columns

Suppose a source system has these columns:

```python
source_columns = {
    "customer_id",
    "customer_name",
    "email",
    "city"
}
```

The target table has:

```python
target_columns = {
    "customer_id",
    "customer_name",
    "email",
    "country"
}
```

Find columns missing in the target:

```python
missing_columns = source_columns - target_columns

print(missing_columns)
```

Output:

```text
{'city'}
```

Find extra columns in the target:

```python
extra_columns = target_columns - source_columns

print(extra_columns)
```

Output:

```text
{'country'}
```

Find common columns:

```python
common_columns = source_columns & target_columns

print(common_columns)
```

Output (order may vary):

```text
{'customer_id', 'customer_name', 'email'}
```

### 15.3 Identify new records

```python
source_ids = {101, 102, 103, 104}
target_ids = {101, 102, 103}

new_ids = source_ids - target_ids

print(new_ids)
```

Output:

```text
{104}
```

The ID `104` exists in the source but not in the target.

### 15.4 Identify records missing from the target

```python
source_ids = {101, 102, 103, 104}
target_ids = {101, 102, 105}

missing_ids = source_ids - target_ids

print(missing_ids)
```

Output:

```text
{103, 104}
```

These source IDs are not present in the target.

### 15.5 Compare data between two environments

```python
dev_tables = {"CUSTOMER", "ORDERS", "PRODUCT"}
prod_tables = {"CUSTOMER", "ORDERS", "PAYMENT"}

missing_in_prod = dev_tables - prod_tables
extra_in_prod = prod_tables - dev_tables

print("Missing in PROD:", missing_in_prod)
print("Extra in PROD:", extra_in_prod)
```

Output:

```text
Missing in PROD: {'PRODUCT'}
Extra in PROD: {'PAYMENT'}
```

### Important Data Engineering limitation

Python sets are useful for small-to-medium collections that fit comfortably in memory. They are not automatically the right choice for comparing millions of records.

For large datasets, use database SQL operations, joins, anti-joins, or distributed Spark transformations instead of collecting all IDs into a Python set.

---

## 16. Time Complexity

Average-case time complexity for common set operations:

| Operation | Average time complexity |
|---|---|
| Add one element | O(1) |
| Remove one element | O(1) |
| Membership check | O(1) |
| Discard one element | O(1) |
| Iterate through a set | O(n) |
| Union | O(n + m) |
| Intersection | O(min(n, m)) in typical implementation scenarios |
| Difference | O(n) in typical implementation scenarios |

Here:
- `n` = number of elements in the first set.
- `m` = number of elements in the second set.

These are average or typical complexity descriptions. Hash collisions and implementation details can affect performance.

---

## 17. Common Mistakes

### Mistake 1: Using `{}` for an empty set

Incorrect:

```python
data = {}
```

This creates a dictionary.

Correct:

```python
data = set()
```

### Mistake 2: Accessing by index

Incorrect:

```python
numbers = {10, 20, 30}
print(numbers[0])
```

Sets do not support indexing.

### Mistake 3: Assuming set order

Incorrect assumption:

```python
numbers = {30, 10, 20}
print(list(numbers)[0])
```

Do not assume the first element will be `10`, `20`, or `30`.

### Mistake 4: Using a mutable list as a set element

Incorrect:

```python
data = {[1, 2], [3, 4]}
```

Lists are unhashable and cannot be set elements.

### Correct:

```python
data = {(1, 2), (3, 4)}

print(data)
```

Tuples containing only hashable elements can be set elements.

### Mistake 5: Expecting `sorted()` to return a set

```python
numbers = {30, 10, 20}

result = sorted(numbers)

print(type(result))
```

Output:

```text
<class 'list'>
```

### Mistake 6: Confusing `remove()` and `discard()`

- `remove()` raises an error if the value is missing.
- `discard()` does not raise an error if the value is missing.

### Mistake 7: Expecting `pop()` to remove a specific value

`pop()` removes an arbitrary element. Use `remove(value)` or `discard(value)` to target a specific element.

---

## 18. Python Set Interview Questions and Answers

### Q1. What is a set in Python?

**Answer:** A set is a mutable collection of unique, hashable elements. It does not guarantee element order and does not support indexing.

### Q2. Does a set allow duplicate values?

**Answer:** No. Duplicate values are automatically removed.

```python
values = {10, 20, 10, 30}
print(values)
```

Output (order may vary):

```text
{10, 20, 30}
```

### Q3. How do you create an empty set?

**Answer:** Use `set()`. Curly braces `{}` create an empty dictionary.

### Q4. Can we access set elements using an index?

**Answer:** No. Sets are unordered and do not support indexing or slicing.

### Q5. What is the difference between `add()` and `update()`?

**Answer:** `add()` inserts one element. `update()` inserts elements from an iterable.

### Q6. What is the difference between `remove()` and `discard()`?

**Answer:** `remove()` raises `KeyError` if the element does not exist. `discard()` does not raise an error.

### Q7. What is the difference between `pop()` and `remove()`?

**Answer:** `pop()` removes and returns an arbitrary element. `remove(value)` removes a specified element.

### Q8. What is union?

**Answer:** Union combines all unique elements from two sets. Use `|` or `union()`.

### Q9. What is intersection?

**Answer:** Intersection returns elements common to both sets. Use `&` or `intersection()`.

### Q10. What is difference?

**Answer:** Difference returns elements in the first set that are not in the second. Use `-` or `difference()`.

### Q11. What is symmetric difference?

**Answer:** It returns elements that exist in either set but not in both. Use `^` or `symmetric_difference()`.

### Q12. What is a frozenset?

**Answer:** A frozenset is an immutable set. It supports set operations but cannot be modified.

### Q13. Can a set contain a list?

**Answer:** No. Lists are mutable and unhashable. A set element must be hashable.

### Q14. What is the average time complexity of checking membership in a set?

**Answer:** O(1) average time complexity because sets use hash-based lookup.

### Q15. How are sets useful in Data Engineering?

**Answer:** Sets help identify unique IDs, compare source and target schemas, find missing or unexpected values, and perform small-scale data validation comparisons.

---

## 19. Quick Revision

| Topic | Remember |
|---|---|
| Create a set | `{1, 2, 3}` |
| Empty set | `set()` |
| Add one value | `add()` |
| Add multiple values | `update()` |
| Remove with error if missing | `remove()` |
| Remove without error if missing | `discard()` |
| Remove arbitrary value | `pop()` |
| Remove everything | `clear()` |
| Check membership | `in`, `not in` |
| Combine sets | `\|` |
| Find common values | `&` |
| Find values only in first set | `-` |
| Find non-common values | `^` |
| Check subset | `<=` |
| Check superset | `>=` |
| Check no common values | `isdisjoint()` |
| Immutable set | `frozenset()` |
| Average membership lookup | O(1) |

**Final takeaway:** Use a list when order and duplicates matter, a tuple for fixed ordered data, and a set when uniqueness and membership checks are important.
