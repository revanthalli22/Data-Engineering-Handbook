# Python Tuples – Practice Questions and Solutions

## Learning objectives

By completing these exercises, you should understand:
- Creating and accessing tuples.
- Indexing and slicing.
- Tuple packing and unpacking.
- Tuple methods.
- Immutability.
- Nested tuples.
- Tuple conversions.
- Practical Data Engineering applications.

Every question includes its solution and expected output.

# LEVEL 1 – EASY

## Q1. Create a tuple containing five numbers and print it.

**Expected output:**

```text
(10, 20, 30, 40, 50)
```

**Solution:**

```python
numbers = (10, 20, 30, 40, 50)

print(numbers)
```

**Explanation:** Parentheses and comma-separated values create a tuple.

## Q2. Access the first and last elements of a tuple.

Given:

```python
employees = ("Ravi", "Kumar", "Revanth", "Arun")
```

**Expected output:**

```text
First: Ravi
Last: Arun
```

**Solution:**

```python
employees = ("Ravi", "Kumar", "Revanth", "Arun")

print("First:", employees[0])
print("Last:", employees[-1])
```

## Q3. Create a single-element tuple.

Create a tuple containing only `100`.

**Expected output:**

```text
(100,)
<class 'tuple'>
```

**Solution:**

```python
number = (100,)

print(number)
print(type(number))
```

**Explanation:** The trailing comma makes it a tuple.

## Q4. Count how many times 20 appears in a tuple.

Given:

```python
numbers = (10, 20, 20, 30, 20, 40)
```

**Expected output:**

```text
20 appears: 3 times
```

**Solution:**

```python
numbers = (10, 20, 20, 30, 20, 40)

count = numbers.count(20)

print("20 appears:", count, "times")
```

## Q5. Find the index of the value 30.

Given:

```python
numbers = (10, 20, 30, 40, 50)
```

**Expected output:**

```text
Index: 2
```

**Solution:**

```python
numbers = (10, 20, 30, 40, 50)

print("Index:", numbers.index(30))
```

# LEVEL 2 – MEDIUM

## Q6. Extract the middle three elements using slicing.

Given:

```python
numbers = (10, 20, 30, 40, 50, 60)
```

**Expected output:**

```text
(20, 30, 40)
```

**Solution:**

```python
numbers = (10, 20, 30, 40, 50, 60)

result = numbers[1:4]

print(result)
```

## Q7. Reverse a tuple without using a loop.

Given:

```python
numbers = (10, 20, 30, 40, 50)
```

**Expected output:**

```text
(50, 40, 30, 20, 10)
```

**Solution:**

```python
numbers = (10, 20, 30, 40, 50)

result = numbers[::-1]

print(result)
```

## Q8. Perform tuple unpacking.

Given:

```python
employee = ("Revanth", 25, "Data Engineering")
```

Extract the name, age and department.

**Expected output:**

```text
Name: Revanth
Age: 25
Department: Data Engineering
```

**Solution:**

```python
employee = ("Revanth", 25, "Data Engineering")

name, age, department = employee

print("Name:", name)
print("Age:", age)
print("Department:", department)
```

## Q9. Find the maximum, minimum and sum of tuple elements.

Given:

```python
numbers = (45, 12, 89, 34, 67)
```

**Expected output:**

```text
Maximum: 89
Minimum: 12
Total: 247
```

**Solution:**

```python
numbers = (45, 12, 89, 34, 67)

print("Maximum:", max(numbers))
print("Minimum:", min(numbers))
print("Total:", sum(numbers))
```

## Q10. Combine two tuples.

Given:

```python
a = (10, 20)
b = (30, 40)
```

**Expected output:**

```text
(10, 20, 30, 40)
```

**Solution:**

```python
a = (10, 20)
b = (30, 40)

result = a + b

print(result)
```

# LEVEL 3 – CHALLENGING

## Q11. Find the second-largest distinct number in a tuple.

Given:

```python
numbers = (10, 50, 30, 50, 40, 20)
```

**Expected output:**

```text
Second largest: 40
```

**Solution:**

```python
numbers = (10, 50, 30, 50, 40, 20)

unique_numbers = set(numbers)

sorted_numbers = sorted(unique_numbers)

second_largest = sorted_numbers[-2]

print("Second largest:", second_largest)
```

**Explanation:**

1. Convert the tuple to a set to remove duplicates.
2. Sort the distinct values.
3. Access the second-last element.

This solution assumes at least two distinct values exist.

## Q12. Convert a tuple into a list, add a new element and convert it back.

Given:

```python
numbers = (10, 20, 30)
```

Add `40`.

**Expected output:**

```text
(10, 20, 30, 40)
```

**Solution:**

```python
numbers = (10, 20, 30)

temporary_list = list(numbers)

temporary_list.append(40)

numbers = tuple(temporary_list)

print(numbers)
```

## Q13. Unpack a tuple using the * operator.

Given:

```python
numbers = (10, 20, 30, 40, 50)
```

Extract the first, middle and last elements.

**Expected output:**

```text
First: 10
Middle: [20, 30, 40]
Last: 50
```

**Solution:**

```python
numbers = (10, 20, 30, 40, 50)

first, *middle, last = numbers

print("First:", first)
print("Middle:", middle)
print("Last:", last)
```

## Q14. Find common elements between two tuples.

Given:

```python
tuple1 = (10, 20, 30, 40)
tuple2 = (30, 40, 50, 60)
```

**Expected output:**

```text
(30, 40)
```

**Solution:**

```python
tuple1 = (10, 20, 30, 40)
tuple2 = (30, 40, 50, 60)

common = []

for value in tuple1:

    if value in tuple2 and value not in common:
        common.append(value)

result = tuple(common)

print(result)
```

## Q15. Flatten a nested tuple by one level.

Given:

```python
nested = ((1, 2), (3, 4), (5, 6))
```

**Expected output:**

```text
(1, 2, 3, 4, 5, 6)
```

**Solution:**

```python
nested = ((1, 2), (3, 4), (5, 6))

result = ()

for subtuple in nested:

    result = result + subtuple

print(result)
```

**Explanation:** Each inner tuple is concatenated into the result.

# DATA ENGINEERING PRACTICE

## Q16. Store database configuration in a tuple.

Given:

- Host: localhost
- Port: 5432
- Database: customer_db
- Username: postgres

Extract and print each value.

**Expected output:**

```text
Host: localhost
Port: 5432
Database: customer_db
Username: postgres
```

**Solution:**

```python
database_config = (
    "localhost",
    5432,
    "customer_db",
    "postgres"
)

host, port, database, username = database_config

print("Host:", host)
print("Port:", port)
print("Database:", database)
print("Username:", username)
```

## Q17. Process database query results.

Given:

```python
query_result = [
    (101, "Revanth", 2500),
    (102, "Ravi", 3500),
    (103, "Kumar", 4500)
]
```

Print customer names and amounts.

**Expected output:**

```text
Revanth 2500
Ravi 3500
Kumar 4500
```

**Solution:**

```python
query_result = [
    (101, "Revanth", 2500),
    (102, "Ravi", 3500),
    (103, "Kumar", 4500)
]

for row in query_result:

    customer_id, name, amount = row

    print(name, amount)
```

## Q18. Calculate failed records from a tuple.

Given:

```python
pipeline_result = (50000, 48000)
```

The first value is extracted records and the second value is loaded records.

**Expected output:**

```text
Extracted: 50000
Loaded: 48000
Failed: 2000
```

**Solution:**

```python
pipeline_result = (50000, 48000)

extracted, loaded = pipeline_result

failed = extracted - loaded

print("Extracted:", extracted)
print("Loaded:", loaded)
print("Failed:", failed)
```

## Q19. Create a function returning three values as a tuple.

Calculate extracted, loaded and failed records.

**Expected output:**

```text
(50000, 48000, 2000)
```

**Solution:**

```python
def calculate_records(extracted, loaded):

    failed = extracted - loaded

    return extracted, loaded, failed


result = calculate_records(50000, 48000)

print(result)
```

**Explanation:** Multiple return values are packed into a tuple.

## Q20. Store source table metadata.

Given:

```python
source_tables = (
    ("OSBSTD", "PostgreSQL", "Incremental"),
    ("OOLINE", "PostgreSQL", "Full"),
    ("MITSTA", "PostgreSQL", "Incremental")
)
```

Print the table name and load type.

**Expected output:**

```text
OSBSTD Incremental
OOLINE Full
MITSTA Incremental
```

**Solution:**

```python
source_tables = (
    ("OSBSTD", "PostgreSQL", "Incremental"),
    ("OOLINE", "PostgreSQL", "Full"),
    ("MITSTA", "PostgreSQL", "Incremental")
)

for table, source, load_type in source_tables:

    print(table, load_type)
```

# OUTPUT-BASED INTERVIEW QUESTIONS

## Q21. What is the output?

```python
data = (10, 20, 30)

print(data[1])
```

**Answer:**

```text
20
```

Explanation: Index 1 represents the second element.

## Q22. What is the output?

```python
data = (10, 20, 30)

print(data[::-1])
```

**Answer:**

```text
(30, 20, 10)
```

Explanation: Negative slicing reverses the tuple.

## Q23. What is the output?

```python
data = (10,)

print(type(data))
```

**Answer:**

```text
<class 'tuple'>
```

Explanation: A trailing comma creates a single-element tuple.

## Q24. What is the output?

```python
data = (10, 20, 20, 30)

print(data.count(20))
```

**Answer:**

```text
2
```

Explanation: The value 20 occurs twice.

## Q25. What is the output?

```python
data = (10, 20, 30)

print(sorted(data))
print(type(sorted(data)))
```

**Answer:**

```text
[10, 20, 30]
<class 'list'>
```

Explanation: `sorted()` returns a list even when the original input is a tuple.

---

# FINAL REVISION CHECKLIST

You should now understand:

- [ ] Creating empty and non-empty tuples.
- [ ] Single-element tuple syntax.
- [ ] Tuple packing and unpacking.
- [ ] Positive and negative indexing.
- [ ] Tuple slicing.
- [ ] Immutability.
- [ ] Mutable objects inside tuples.
- [ ] count() and index().
- [ ] Built-in functions.
- [ ] Concatenation and repetition.
- [ ] Membership operators.
- [ ] Nested tuples.
- [ ] Tuple-to-list and list-to-tuple conversion.
- [ ] Tuples as dictionary keys.
- [ ] Returning multiple values from functions.
- [ ] Data Engineering applications.

**End of Topic 02 – Python Tuples Practice and Solutions**
