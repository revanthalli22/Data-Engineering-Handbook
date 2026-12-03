# Python Comprehensions – Complete Beginner Notes

## 1. What Are Comprehensions?

Comprehensions are a concise way to create new collections from existing iterables.

An **iterable** is an object that can be looped over, such as:
- Lists
- Tuples
- Sets
- Dictionaries
- Strings
- Ranges

Instead of writing multiple lines with a loop and `append()`, we can often create a collection in one expression.

### Normal loop example

```python
numbers = [1, 2, 3, 4, 5]

squares = []

for number in numbers:
    squares.append(number ** 2)

print(squares)
```

Output:

```text
[1, 4, 9, 16, 25]
```

### Same logic using list comprehension

```python
numbers = [1, 2, 3, 4, 5]

squares = [number ** 2 for number in numbers]

print(squares)
```

Output:

```text
[1, 4, 9, 16, 25]
```

Both approaches produce the same result.

---

## 2. Types of Comprehensions

Python provides four common comprehension-related forms:

| Type | Syntax | Result |
|---|---|---|
| List comprehension | `[expression for item in iterable]` | List |
| Set comprehension | `{expression for item in iterable}` | Set |
| Dictionary comprehension | `{key: value for item in iterable}` | Dictionary |
| Generator expression | `(expression for item in iterable)` | Generator |

We will study each one.

---

## 3. List Comprehension

List comprehension creates a new list from an iterable.

### Syntax

```python
[expression for item in iterable]
```

Breakdown:

- `expression`: What value should be added to the new list?
- `item`: The current element being processed.
- `iterable`: The original collection.

### 3.1 Create a list of numbers

```python
numbers = [1, 2, 3, 4, 5]

result = [number for number in numbers]

print(result)
```

Output:

```text
[1, 2, 3, 4, 5]
```

### 3.2 Create squares

```python
numbers = [1, 2, 3, 4, 5]

squares = [number ** 2 for number in numbers]

print(squares)
```

Output:

```text
[1, 4, 9, 16, 25]
```

### 3.3 Convert strings to uppercase

```python
names = ["arun", "ravi", "priya"]

uppercase_names = [name.upper() for name in names]

print(uppercase_names)
```

Output:

```text
['ARUN', 'RAVI', 'PRIYA']
```

### 3.4 Extract values from a list of dictionaries

```python
employees = [
    {"name": "Arun", "salary": 40000},
    {"name": "Ravi", "salary": 35000},
    {"name": "Priya", "salary": 45000}
]

names = [employee["name"] for employee in employees]

print(names)
```

Output:

```text
['Arun', 'Ravi', 'Priya']
```

---

## 4. List Comprehension With Conditions

Sometimes we do not want every item from the original collection.

We can add an `if` condition.

### Syntax

```python
[expression for item in iterable if condition]
```

### 4.1 Get only even numbers

```python
numbers = [1, 2, 3, 4, 5, 6]

even_numbers = [number for number in numbers if number % 2 == 0]

print(even_numbers)
```

Output:

```text
[2, 4, 6]
```

Explanation:
- `number % 2 == 0` checks whether the number is even.
- Only numbers satisfying the condition are included.

### 4.2 Get only odd numbers

```python
numbers = [1, 2, 3, 4, 5, 6]

odd_numbers = [number for number in numbers if number % 2 != 0]

print(odd_numbers)
```

Output:

```text
[1, 3, 5]
```

### 4.3 Filter names starting with A

```python
names = ["Arun", "Ravi", "Anil", "Priya"]

result = [name for name in names if name.startswith("A")]

print(result)
```

Output:

```text
['Arun', 'Anil']
```

### 4.4 Filter employees based on salary

```python
employees = [
    {"name": "Arun", "salary": 40000},
    {"name": "Ravi", "salary": 35000},
    {"name": "Priya", "salary": 45000}
]

high_salary = [
    employee
    for employee in employees
    if employee["salary"] > 40000
]

print(high_salary)
```

Output:

```text
[{'name': 'Priya', 'salary': 45000}]
```

---

## 5. List Comprehension With `if-else`

If you want to transform every item differently based on a condition, put `if-else` before the `for`.

### Syntax

```python
[expression_if_true if condition else expression_if_false
 for item in iterable]
```

### Example: Label numbers as even or odd

```python
numbers = [1, 2, 3, 4, 5]

result = [
    "Even" if number % 2 == 0 else "Odd"
    for number in numbers
]

print(result)
```

Output:

```text
['Odd', 'Even', 'Odd', 'Even', 'Odd']
```

### Important difference

**Filtering condition:**

```python
[number for number in numbers if number % 2 == 0]
```

Only matching values are included.

**Conditional transformation:**

```python
["Even" if number % 2 == 0 else "Odd" for number in numbers]
```

Every value is included, but its output is transformed.

---

## 6. Nested List Comprehension

A nested comprehension can contain more than one `for` clause.

### Example

```python
matrix = [
    [1, 2],
    [3, 4],
    [5, 6]
]

result = [number for row in matrix for number in row]

print(result)
```

Output:

```text
[1, 2, 3, 4, 5, 6]
```

Equivalent normal loop:

```python
result = []

for row in matrix:
    for number in row:
        result.append(number)

print(result)
```

### Understanding the order

```python
[number for row in matrix for number in row]
```

Read it as:

1. Take one `row` from `matrix`.
2. Take one `number` from that row.
3. Add the number to the result.
4. Continue through all rows.

---

## 7. Set Comprehension

Set comprehension creates a set.

### Syntax

```python
{expression for item in iterable}
```

### Example: Create unique squares

```python
numbers = [1, 2, 2, 3, 3, 4]

squares = {number ** 2 for number in numbers}

print(squares)
```

Output:

```text
{1, 4, 9, 16}
```

Duplicate results are removed automatically.

### Set comprehension with a condition

```python
numbers = [1, 2, 3, 4, 5, 6]

even_numbers = {number for number in numbers if number % 2 == 0}

print(even_numbers)
```

Output:

```text
{2, 4, 6}
```

Remember: Set output order is not guaranteed.

---

## 8. Dictionary Comprehension

Dictionary comprehension creates a dictionary using a compact expression.

### Syntax

```python
{key_expression: value_expression for item in iterable}
```

### 8.1 Create squares dictionary

```python
numbers = [1, 2, 3, 4, 5]

squares = {
    number: number ** 2
    for number in numbers
}

print(squares)
```

Output:

```text
{1: 1, 2: 4, 3: 9, 4: 16, 5: 25}
```

### 8.2 Dictionary comprehension with a condition

```python
numbers = [1, 2, 3, 4, 5, 6]

even_squares = {
    number: number ** 2
    for number in numbers
    if number % 2 == 0
}

print(even_squares)
```

Output:

```text
{2: 4, 4: 16, 6: 36}
```

### 8.3 Convert names to uppercase using dictionary comprehension

```python
names = ["arun", "ravi", "priya"]

result = {
    name: name.upper()
    for name in names
}

print(result)
```

Output:

```text
{'arun': 'ARUN', 'ravi': 'RAVI', 'priya': 'PRIYA'}
```

### 8.4 Create a dictionary from two lists

```python
keys = ["name", "age", "city"]
values = ["Arun", 25, "Chennai"]

result = {
    key: value
    for key, value in zip(keys, values)
}

print(result)
```

Output:

```text
{'name': 'Arun', 'age': 25, 'city': 'Chennai'}
```

---

## 9. Dictionary Comprehension From Existing Dictionaries

### Example: Increase every employee salary by 10%

```python
salaries = {
    "Arun": 40000,
    "Ravi": 35000,
    "Priya": 45000
}

updated_salaries = {
    name: salary * 1.10
    for name, salary in salaries.items()
}

print(updated_salaries)
```

Output:

```text
{'Arun': 44000.0, 'Ravi': 38500.0, 'Priya': 49500.0}
```

### Filter dictionary entries

```python
salaries = {
    "Arun": 40000,
    "Ravi": 35000,
    "Priya": 45000
}

high_salaries = {
    name: salary
    for name, salary in salaries.items()
    if salary > 40000
}

print(high_salaries)
```

Output:

```text
{'Priya': 45000}
```

---

## 10. Generator Expressions

A generator expression creates a generator instead of immediately creating a complete list.

### Syntax

```python
(expression for item in iterable)
```

Example:

```python
numbers = [1, 2, 3, 4, 5]

squares = (number ** 2 for number in numbers)

print(squares)
print(list(squares))
```

Output:

```text
<generator object ...>
[1, 4, 9, 16, 25]
```

The generator produces values as they are requested.

### Use a generator in `sum()`

```python
numbers = [1, 2, 3, 4, 5]

total = sum(number ** 2 for number in numbers)

print(total)
```

Output:

```text
55
```

### List comprehension vs generator expression

| Feature | List comprehension | Generator expression |
|---|---|---|
| Syntax | `[x for x in data]` | `(x for x in data)` |
| Result | List | Generator |
| Evaluation | Creates all results immediately | Produces values when requested |
| Memory | Stores the resulting list | Does not store the entire result list |
| Reuse | Can iterate repeatedly | Usually consumed as values are requested |

Generators are useful when processing large sequences without creating a complete intermediate list.

---

## 11. Comprehensions With Strings

### Convert every character to uppercase

```python
word = "python"

letters = [character.upper() for character in word]

print(letters)
```

Output:

```text
['P', 'Y', 'T', 'H', 'O', 'N']
```

### Extract vowels

```python
word = "dataengineering"

vowels = [character for character in word if character in "aeiou"]

print(vowels)
```

Output:

```text
['a', 'e', 'e', 'i', 'e', 'e']
```

---

## 12. Comprehensions With Nested Data

This is particularly useful for working with API responses and lists of dictionaries.

### Extract employee names

```python
employees = [
    {"name": "Arun", "salary": 40000},
    {"name": "Ravi", "salary": 35000},
    {"name": "Priya", "salary": 45000}
]

names = [employee["name"] for employee in employees]

print(names)
```

Output:

```text
['Arun', 'Ravi', 'Priya']
```

### Filter employees

```python
high_salary_employees = [
    employee
    for employee in employees
    if employee["salary"] > 40000
]

print(high_salary_employees)
```

Output:

```text
[{'name': 'Priya', 'salary': 45000}]
```

### Extract nested product names

```python
orders = [
    {
        "order_id": 1,
        "items": [
            {"product": "Laptop"},
            {"product": "Mouse"}
        ]
    },
    {
        "order_id": 2,
        "items": [
            {"product": "Keyboard"}
        ]
    }
]

product_names = [
    item["product"]
    for order in orders
    for item in order["items"]
]

print(product_names)
```

Output:

```text
['Laptop', 'Mouse', 'Keyboard']
```

---

## 13. Normal Loops vs Comprehensions

Both approaches are valid. Comprehensions are not always better.

### Normal loop

```python
numbers = [1, 2, 3, 4, 5]

result = []

for number in numbers:
    if number % 2 == 0:
        result.append(number ** 2)

print(result)
```

### List comprehension

```python
numbers = [1, 2, 3, 4, 5]

result = [
    number ** 2
    for number in numbers
    if number % 2 == 0
]

print(result)
```

Output from both:

```text
[4, 16]
```

### When to use each

Use comprehensions when:
- The transformation is simple.
- The condition is easy to understand.
- You are creating a new collection.

Use normal loops when:
- Logic has multiple steps.
- You need complex branching.
- You need logging or exception handling.
- The comprehension becomes difficult to read.

**Important:** Readability is more important than writing the shortest possible code.

---

## 14. Data Engineering Use Cases

### Use case 1: Extract customer IDs from API records

```python
customers = [
    {"customer_id": 101, "name": "Arun"},
    {"customer_id": 102, "name": "Ravi"},
    {"customer_id": 103, "name": "Priya"}
]

customer_ids = [
    customer["customer_id"]
    for customer in customers
]

print(customer_ids)
```

Output:

```text
[101, 102, 103]
```

### Use case 2: Filter active customers

```python
customers = [
    {"customer_id": 101, "status": "active"},
    {"customer_id": 102, "status": "inactive"},
    {"customer_id": 103, "status": "active"}
]

active_customers = [
    customer
    for customer in customers
    if customer["status"] == "active"
]

print(active_customers)
```

Output:

```text
[
    {'customer_id': 101, 'status': 'active'},
    {'customer_id': 103, 'status': 'active'}
]
```

### Use case 3: Build a customer lookup dictionary

```python
customers = [
    {"customer_id": 101, "name": "Arun"},
    {"customer_id": 102, "name": "Ravi"}
]

customer_lookup = {
    customer["customer_id"]: customer["name"]
    for customer in customers
}

print(customer_lookup)
```

Output:

```text
{101: 'Arun', 102: 'Ravi'}
```

### Use case 4: Extract unique source columns

```python
source_records = [
    {"customer_id": 101, "name": "Arun"},
    {"customer_id": 102, "name": "Ravi"}
]

all_columns = {
    column
    for record in source_records
    for column in record.keys()
}

print(all_columns)
```

Output (order may vary):

```text
{'customer_id', 'name'}
```

### Use case 5: Convert source records into target format

```python
source_records = [
    {"CUST_ID": 101, "CUST_NAME": "Arun"},
    {"CUST_ID": 102, "CUST_NAME": "Ravi"}
]

target_records = [
    {
        "customer_id": record["CUST_ID"],
        "customer_name": record["CUST_NAME"]
    }
    for record in source_records
]

print(target_records)
```

Output:

```text
[
    {'customer_id': 101, 'customer_name': 'Arun'},
    {'customer_id': 102, 'customer_name': 'Ravi'}
]
```

### Use case 6: Calculate total values using a generator expression

```python
orders = [
    {"order_id": 1, "amount": 500},
    {"order_id": 2, "amount": 300},
    {"order_id": 3, "amount": 700}
]

total_amount = sum(order["amount"] for order in orders)

print(total_amount)
```

Output:

```text
1500
```

**Production consideration:** Comprehensions create collections in memory. For large datasets, use streaming, generators, database queries or distributed processing where appropriate. A generator expression can reduce intermediate memory usage, but it does not automatically make every operation faster.

---

## 15. Common Mistakes

### Mistake 1: Confusing filtering and transformation

Filtering:

```python
[x for x in numbers if x > 2]
```

Transformation:

```python
[x * 2 for x in numbers]
```

### Mistake 2: Putting `if-else` in the wrong position

Filtering condition:

```python
[x for x in numbers if x > 2]
```

Conditional expression:

```python
["High" if x > 2 else "Low" for x in numbers]
```

### Mistake 3: Forgetting the output collection type

```python
[x for x in numbers]       # List
{x for x in numbers}       # Set
{x: x * 2 for x in numbers}  # Dictionary
(x for x in numbers)       # Generator
```

### Mistake 4: Writing complicated comprehensions

If the logic is difficult to understand, use a normal loop.

### Mistake 5: Expecting a generator to behave like a list

A generator is consumed as it is iterated. It does not support indexing like a list.

### Mistake 6: Ignoring duplicate values in set comprehension

Set comprehensions remove duplicates automatically.

---

## 16. Time and Memory Considerations

Comprehensions generally perform similarly to equivalent loops, and they are often concise. Performance depends on the operation and data size.

| Form | Output storage |
|---|---|
| List comprehension | Stores all generated elements in a list |
| Set comprehension | Stores unique elements in a set |
| Dictionary comprehension | Stores key-value pairs in a dictionary |
| Generator expression | Produces elements on demand |

For an input containing `n` elements:
- A list comprehension generally needs O(n) output space.
- A set comprehension can use O(n) space in the worst case.
- A dictionary comprehension can use O(n) space in the worst case.
- A generator expression generally uses O(1) auxiliary iteration space, excluding memory retained by its input and the values held during iteration.

---

## 17. Interview Questions and Answers

### Q1. What is list comprehension?

**Answer:** A concise way to create a new list from an iterable using an expression and optional condition.

### Q2. What is the syntax of list comprehension?

**Answer:** `[expression for item in iterable if condition]`. The condition is optional.

### Q3. What is set comprehension?

**Answer:** A concise way to create a set using `{expression for item in iterable}`.

### Q4. What is dictionary comprehension?

**Answer:** A concise way to create a dictionary using `{key: value for item in iterable}`.

### Q5. What is a generator expression?

**Answer:** An expression that produces a generator, allowing values to be generated as needed.

### Q6. What is the difference between list comprehension and generator expression?

**Answer:** A list comprehension creates and stores a list immediately. A generator expression produces values on demand.

### Q7. Can we use conditions in comprehensions?

**Answer:** Yes. Conditions can filter elements or choose between alternative expressions using `if-else`.

### Q8. What is nested comprehension?

**Answer:** A comprehension with multiple `for` clauses, often used to flatten nested iterables.

### Q9. Can dictionary comprehension use an existing dictionary?

**Answer:** Yes. Use `.items()` to iterate over key-value pairs.

### Q10. Are comprehensions always better than loops?

**Answer:** No. They are useful for simple transformations and filtering. Normal loops are often clearer for complex logic.

### Q11. Which comprehension removes duplicates?

**Answer:** Set comprehension, because sets store unique elements.

### Q12. How are comprehensions useful in Data Engineering?

**Answer:** They help extract fields, filter records, transform API responses, build lookup dictionaries and standardize data.

---

## 18. Quick Revision

| Type | Syntax |
|---|---|
| List comprehension | `[x for x in data]` |
| List with condition | `[x for x in data if condition]` |
| List with if-else | `[A if condition else B for x in data]` |
| Set comprehension | `{x for x in data}` |
| Dictionary comprehension | `{key: value for x in data}` |
| Generator expression | `(x for x in data)` |
| Nested comprehension | `[x for row in data for x in row]` |
| Extract dictionary values | `[item["name"] for item in records]` |
| Filter dictionary records | `[item for item in records if condition]` |
| Create lookup dictionary | `{item["id"]: item["name"] for item in records}` |

**Final takeaway:** Learn normal loops first, then use comprehensions to express simple collection transformations clearly. Comprehensions are frequently used when processing lists of dictionaries and JSON-like records in Python ETL workflows.
