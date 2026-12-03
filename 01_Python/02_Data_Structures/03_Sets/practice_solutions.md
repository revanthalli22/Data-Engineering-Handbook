# Python Sets – Practice Questions and Solutions

This practice file contains beginner, intermediate, challenging, interview and Data Engineering questions.

**Important:** Every question includes its solution and expected output immediately below it.

---

# Section 1 – Beginner Level

## Q1. Create a set containing five numbers and print it.

**Solution:**

```python
numbers = {10, 20, 30, 40, 50}

print(numbers)
```

**Output:**

```text
{10, 20, 30, 40, 50}
```

## Q2. Remove duplicate values from a list using a set.

**Solution:**

```python
numbers = [10, 20, 10, 30, 20, 40]

unique_numbers = set(numbers)

print(unique_numbers)
```

**Output (order may vary):**

```text
{10, 20, 30, 40}
```

## Q3. Create an empty set and print its data type.

**Solution:**

```python
my_set = set()

print(my_set)
print(type(my_set))
```

**Output:**

```text
set()
<class 'set'>
```

## Q4. Add the number 50 to an existing set.

**Solution:**

```python
numbers = {10, 20, 30, 40}

numbers.add(50)

print(numbers)
```

**Output:**

```text
{10, 20, 30, 40, 50}
```

## Q5. Add multiple elements to a set using `update()`.

**Solution:**

```python
numbers = {10, 20}

numbers.update([30, 40, 50])

print(numbers)
```

**Output:**

```text
{10, 20, 30, 40, 50}
```

## Q6. Remove the number 20 using `remove()`.

**Solution:**

```python
numbers = {10, 20, 30, 40}

numbers.remove(20)

print(numbers)
```

**Output:**

```text
{10, 30, 40}
```

## Q7. Remove an element that may not exist without raising an error.

**Solution:**

```python
numbers = {10, 20, 30}

numbers.discard(50)

print(numbers)
```

**Output:**

```text
{10, 20, 30}
```

## Q8. Check whether the number 30 exists in a set.

**Solution:**

```python
numbers = {10, 20, 30, 40}

if 30 in numbers:
    print("30 exists")
else:
    print("30 does not exist")
```

**Output:**

```text
30 exists
```

---

# Section 2 – Intermediate Level

## Q9. Find the union of two sets.

**Solution:**

```python
A = {1, 2, 3}
B = {3, 4, 5}

result = A | B

print(result)
```

**Output:**

```text
{1, 2, 3, 4, 5}
```

## Q10. Find the common elements between two sets.

**Solution:**

```python
A = {10, 20, 30, 40}
B = {30, 40, 50, 60}

result = A & B

print(result)
```

**Output:**

```text
{30, 40}
```

## Q11. Find elements that exist in A but not in B.

**Solution:**

```python
A = {1, 2, 3, 4, 5}
B = {3, 4, 5, 6}

result = A - B

print(result)
```

**Output:**

```text
{1, 2}
```

## Q12. Find the symmetric difference between two sets.

**Solution:**

```python
A = {1, 2, 3, 4}
B = {3, 4, 5, 6}

result = A ^ B

print(result)
```

**Output:**

```text
{1, 2, 5, 6}
```

## Q13. Check whether one set is a subset of another.

**Solution:**

```python
A = {10, 20}
B = {10, 20, 30, 40}

print(A.issubset(B))
```

**Output:**

```text
True
```

## Q14. Check whether two sets are disjoint.

**Solution:**

```python
A = {1, 2, 3}
B = {4, 5, 6}

print(A.isdisjoint(B))
```

**Output:**

```text
True
```

## Q15. Convert a set into a sorted list.

**Solution:**

```python
numbers = {50, 10, 40, 20, 30}

result = sorted(numbers)

print(result)
```

**Output:**

```text
[10, 20, 30, 40, 50]
```

## Q16. Find the number of unique values in a list.

**Solution:**

```python
numbers = [10, 20, 10, 30, 20, 40, 50, 50]

unique_count = len(set(numbers))

print(unique_count)
```

**Output:**

```text
5
```

Explanation: The unique values are `10`, `20`, `30`, `40` and `50`.

---

# Section 3 – Challenging Level

## Q17. Find all unique vowels present in a word.

**Solution:**

```python
word = "dataengineering"

vowels = {"a", "e", "i", "o", "u"}

result = set(word) & vowels

print(result)
```

**Output (order may vary):**

```text
{'a', 'e', 'i'}
```

Explanation:
- `set(word)` creates unique characters.
- `&` finds the characters that are also vowels.

## Q18. Find duplicate values in a list using sets.

**Solution:**

```python
numbers = [10, 20, 30, 10, 40, 20, 50]

seen = set()
duplicates = set()

for number in numbers:
    if number in seen:
        duplicates.add(number)
    else:
        seen.add(number)

print("Duplicates:", duplicates)
```

**Output:**

```text
Duplicates: {10, 20}
```

Explanation:
- `seen` stores values encountered earlier.
- If a value is already in `seen`, it is a duplicate.
- `duplicates` stores the duplicate values.

## Q19. Find values that appear in exactly one of two lists.

**Solution:**

```python
list_a = [1, 2, 3, 4]
list_b = [3, 4, 5, 6]

result = set(list_a) ^ set(list_b)

print(result)
```

**Output:**

```text
{1, 2, 5, 6}
```

## Q20. Find the common elements across three sets.

**Solution:**

```python
A = {10, 20, 30, 40}
B = {20, 30, 50}
C = {20, 30, 60}

result = A & B & C

print(result)
```

**Output:**

```text
{20, 30}
```

## Q21. Find all unique words in a sentence.

**Solution:**

```python
sentence = "python is useful and python is powerful"

words = sentence.split()

unique_words = set(words)

print(unique_words)
print("Unique word count:", len(unique_words))
```

**Output (set order may vary):**

```text
{'python', 'is', 'useful', 'and', 'powerful'}
Unique word count: 5
```

---

# Section 4 – Data Engineering Use Cases

## Q22. Compare source and target table columns. Find missing and extra columns.

**Scenario:** A source table has four columns, but the target table has a different schema.

**Solution:**

```python
source_columns = {
    "customer_id",
    "customer_name",
    "email",
    "city"
}

target_columns = {
    "customer_id",
    "customer_name",
    "email",
    "country"
}

missing_columns = source_columns - target_columns
extra_columns = target_columns - source_columns

print("Missing columns:", missing_columns)
print("Extra columns:", extra_columns)
```

**Output:**

```text
Missing columns: {'city'}
Extra columns: {'country'}
```

**Data Engineering explanation:**

This type of comparison can help validate source and target schemas before a data pipeline executes.

## Q23. Identify new customer records that exist in the source but not in the target.

**Scenario:**

Source customer IDs:

`101, 102, 103, 104, 105`

Target customer IDs:

`101, 102, 103`

**Solution:**

```python
source_ids = {101, 102, 103, 104, 105}
target_ids = {101, 102, 103}

new_records = source_ids - target_ids

print("New records:", new_records)
```

**Output:**

```text
New records: {104, 105}
```

**Data Engineering explanation:**

The result identifies IDs present in the source but absent from the target. This can be useful in small-scale reconciliation checks.

## Q24. Compare DEV and PROD table names.

**Scenario:** You need to identify tables that exist in DEV but not PROD and tables that exist in PROD but not DEV.

**Solution:**

```python
dev_tables = {
    "CUSTOMER",
    "ORDERS",
    "PRODUCT",
    "PAYMENT"
}

prod_tables = {
    "CUSTOMER",
    "ORDERS",
    "PRODUCT",
    "INVENTORY"
}

missing_in_prod = dev_tables - prod_tables
extra_in_prod = prod_tables - dev_tables

print("Missing in PROD:", missing_in_prod)
print("Extra in PROD:", extra_in_prod)
```

**Output:**

```text
Missing in PROD: {'PAYMENT'}
Extra in PROD: {'INVENTORY'}
```

**Data Engineering explanation:**

This helps identify schema or deployment differences between environments.

## Q25. Identify duplicate customer IDs and display a data-quality result.

**Scenario:** A source dataset contains repeated customer IDs. Identify duplicates and report whether the data passes the duplicate check.

**Solution:**

```python
customer_ids = [
    101,
    102,
    103,
    101,
    104,
    102,
    105
]

seen_ids = set()
duplicate_ids = set()

for customer_id in customer_ids:

    if customer_id in seen_ids:
        duplicate_ids.add(customer_id)

    else:
        seen_ids.add(customer_id)

if len(duplicate_ids) == 0:
    print("Data Quality Check: PASSED")
else:
    print("Data Quality Check: FAILED")
    print("Duplicate Customer IDs:", duplicate_ids)
```

**Output:**

```text
Data Quality Check: FAILED
Duplicate Customer IDs: {101, 102}
```

**Data Engineering explanation:**

This is a basic duplicate detection check. In a real pipeline, you could log the duplicate count and decide whether to reject, quarantine, or deduplicate the records based on business rules.

For very large datasets, implement this type of validation using SQL or distributed Spark operations rather than loading every ID into a local Python set.

---

# Section 5 – Output-Based Interview Questions

## Q26. What is the output?

```python
numbers = {10, 20, 30, 10, 20}

print(len(numbers))
```

**Answer:**

```text
3
```

Explanation: Duplicate elements are stored only once.

## Q27. What is the output?

```python
A = {1, 2, 3}
B = {3, 4, 5}

print(A - B)
print(B - A)
```

**Answer:**

```text
{1, 2}
{4, 5}
```

Explanation: Difference depends on the order of the operands.

## Q28. What is the output?

```python
numbers = {10, 20, 30}

numbers.add(40)
numbers.add(10)

print(len(numbers))
```

**Answer:**

```text
4
```

Explanation: `40` is added, but `10` is already present.

## Q29. What happens when this code executes?

```python
numbers = {10, 20, 30}

print(numbers[0])
```

**Answer:**

It raises:

```text
TypeError: 'set' object is not subscriptable
```

Explanation: Sets do not support indexing.

## Q30. What is the output?

```python
numbers = {10, 20, 30}

numbers.discard(100)

print(len(numbers))
```

**Answer:**

```text
3
```

Explanation: `discard()` does not raise an error if the value does not exist.

---

# Final Revision Checklist

Use this checklist to verify your understanding before moving to Dictionaries.

- [ ] I understand what a set is.
- [ ] I understand why duplicate values are removed.
- [ ] I can create an empty set and a non-empty set.
- [ ] I understand why `{}` creates a dictionary.
- [ ] I know that sets do not support indexing or slicing.
- [ ] I can add one or multiple elements.
- [ ] I understand `remove()`, `discard()`, `pop()` and `clear()`.
- [ ] I can check membership using `in` and `not in`.
- [ ] I understand union, intersection, difference and symmetric difference.
- [ ] I can check subsets, supersets and disjoint sets.
- [ ] I understand `frozenset`.
- [ ] I can identify duplicate values using sets.
- [ ] I can compare source and target columns.
- [ ] I can identify new and missing IDs.
- [ ] I understand when sets are unsuitable for large-scale Data Engineering workloads.

**Module completion target:** Be able to explain each operation, write the code without copying, and solve the Data Engineering examples independently.
