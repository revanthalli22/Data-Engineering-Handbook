# Python Lists – Practice Questions and Solutions

## Learning objective

Practise creating, accessing, modifying, searching, sorting and processing Python lists.

Each question includes:
- Problem statement.
- Expected output.
- Solution code.
- Explanation.

---

# LEVEL 1 – EASY

## Q1. Create a list of five numbers and print it.

**Expected output:**

```text
[10, 20, 30, 40, 50]
```

**Solution:**

```python
numbers = [10, 20, 30, 40, 50]

print(numbers)
```

**Explanation:** Square brackets create a list.

## Q2. Access the first and last elements of a list.

Given:

```python
customers = ["Ravi", "Kumar", "Revanth", "Arun"]
```

**Expected output:**

```text
First: Ravi
Last: Arun
```

**Solution:**

```python
customers = ["Ravi", "Kumar", "Revanth", "Arun"]

print("First:", customers[0])
print("Last:", customers[-1])
```

**Explanation:** Index `0` accesses the first element and index `-1` accesses the last element.

## Q3. Add an element to a list using append().

Given:

```python
numbers = [10, 20, 30]
```

Add `40`.

**Expected output:**

```text
[10, 20, 30, 40]
```

**Solution:**

```python
numbers = [10, 20, 30]

numbers.append(40)

print(numbers)
```

## Q4. Remove a particular element using remove().

Given:

```python
numbers = [10, 20, 30, 40]
```

Remove `30`.

**Expected output:**

```text
[10, 20, 40]
```

**Solution:**

```python
numbers = [10, 20, 30, 40]

numbers.remove(30)

print(numbers)
```

## Q5. Find the length of a list.

Given:

```python
employees = ["Ravi", "Kumar", "Revanth", "Arun"]
```

**Expected output:**

```text
4
```

**Solution:**

```python
employees = ["Ravi", "Kumar", "Revanth", "Arun"]

print(len(employees))
```

---

# LEVEL 2 – MEDIUM

## Q6. Find the sum of all elements in a list.

Given:

```python
numbers = [10, 20, 30, 40, 50]
```

**Expected output:**

```text
Total: 150
```

**Solution:**

```python
numbers = [10, 20, 30, 40, 50]

total = sum(numbers)

print("Total:", total)
```

**Explanation:** `sum()` adds all numeric elements.

## Q7. Find the largest and smallest numbers.

Given:

```python
numbers = [45, 12, 89, 34, 67]
```

**Expected output:**

```text
Maximum: 89
Minimum: 12
```

**Solution:**

```python
numbers = [45, 12, 89, 34, 67]

print("Maximum:", max(numbers))
print("Minimum:", min(numbers))
```

## Q8. Reverse a list without using reverse().

Given:

```python
numbers = [10, 20, 30, 40, 50]
```

**Expected output:**

```text
[50, 40, 30, 20, 10]
```

**Solution:**

```python
numbers = [10, 20, 30, 40, 50]

result = numbers[::-1]

print(result)
```

**Explanation:** The negative step traverses the list backward.

## Q9. Remove duplicate elements while preserving their original order.

Given:

```python
numbers = [10, 20, 20, 30, 10, 40]
```

**Expected output:**

```text
[10, 20, 30, 40]
```

**Solution:**

```python
numbers = [10, 20, 20, 30, 10, 40]

unique_numbers = list(dict.fromkeys(numbers))

print(unique_numbers)
```

**Explanation:** Dictionary keys are unique and preserve insertion order.

## Q10. Count how many times a value appears.

Given:

```python
numbers = [10, 20, 20, 30, 20, 40]
```

Find how many times `20` appears.

**Expected output:**

```text
20 appears: 3 times
```

**Solution:**

```python
numbers = [10, 20, 20, 30, 20, 40]

count = numbers.count(20)

print("20 appears:", count, "times")
```

---

# LEVEL 3 – CHALLENGING

## Q11. Find the second-largest distinct number without using sorted().

Given:

```python
numbers = [10, 50, 30, 50, 40, 20]
```

**Expected output:**

```text
Second largest: 40
```

**Solution:**

```python
numbers = [10, 50, 30, 50, 40, 20]

unique_numbers = list(set(numbers))

largest = max(unique_numbers)

unique_numbers.remove(largest)

second_largest = max(unique_numbers)

print("Second largest:", second_largest)
```

**Explanation:**

1. Remove duplicate values.
2. Find the largest value.
3. Remove the largest value.
4. Find the maximum among the remaining values.

Note: This solution assumes at least two distinct values exist.

## Q12. Separate even and odd numbers into two lists.

Given:

```python
numbers = [10, 15, 20, 25, 30, 35]
```

**Expected output:**

```text
Even: [10, 20, 30]
Odd: [15, 25, 35]
```

**Solution:**

```python
numbers = [10, 15, 20, 25, 30, 35]

even_numbers = []
odd_numbers = []

for number in numbers:

    if number % 2 == 0:
        even_numbers.append(number)

    else:
        odd_numbers.append(number)

print("Even:", even_numbers)
print("Odd:", odd_numbers)
```

**Explanation:** The modulus operator checks whether a number is divisible by two.

## Q13. Find common elements between two lists.

Given:

```python
list1 = [10, 20, 30, 40]
list2 = [30, 40, 50, 60]
```

**Expected output:**

```text
[30, 40]
```

**Solution:**

```python
list1 = [10, 20, 30, 40]
list2 = [30, 40, 50, 60]

common = []

for number in list1:

    if number in list2 and number not in common:
        common.append(number)

print(common)
```

**Explanation:** Check each element in the first list against the second list.

## Q14. Flatten a nested list by one level.

Given:

```python
nested = [[1, 2], [3, 4], [5, 6]]
```

**Expected output:**

```text
[1, 2, 3, 4, 5, 6]
```

**Solution:**

```python
nested = [[1, 2], [3, 4], [5, 6]]

result = []

for sublist in nested:

    for number in sublist:
        result.append(number)

print(result)
```

**Explanation:** The outer loop accesses each inner list. The inner loop accesses its elements.

## Q15. Calculate the total sales from a list of transaction amounts.

Given:

```python
sales = [1200, 2500, 1800, 3000, 1500]
```

**Expected output:**

```text
Total sales: 10000
Average sales: 2000.0
```

**Solution:**

```python
sales = [1200, 2500, 1800, 3000, 1500]

total_sales = sum(sales)

average_sales = total_sales / len(sales)

print("Total sales:", total_sales)
print("Average sales:", average_sales)
```

**Explanation:** The sum is divided by the number of transactions to calculate the average.

---

# DATA ENGINEERING PRACTICE

## Q16. Process a list of source tables.

Given:

```python
source_tables = ["OSBSTD", "OOLINE", "MITSTA", "FGLEDG"]
```

Print a processing message for every table.

**Expected output:**

```text
Processing table: OSBSTD
Processing table: OOLINE
Processing table: MITSTA
Processing table: FGLEDG
```

**Solution:**

```python
source_tables = ["OSBSTD", "OOLINE", "MITSTA", "FGLEDG"]

for table in source_tables:

    print("Processing table:", table)
```

## Q17. Validate required columns.

Given:

```python
required_columns = ["customer_id", "name", "email"]

actual_columns = ["customer_id", "name", "city"]
```

Identify missing columns.

**Expected output:**

```text
Missing columns: ['email']
```

**Solution:**

```python
required_columns = ["customer_id", "name", "email"]

actual_columns = ["customer_id", "name", "city"]

missing_columns = []

for column in required_columns:

    if column not in actual_columns:
        missing_columns.append(column)

print("Missing columns:", missing_columns)
```

## Q18. Calculate successful and failed records.

Given:

```python
extracted_records = [1000, 2000, 3000]
loaded_records = [950, 1950, 2900]
```

Calculate total extracted, total loaded and failed records.

**Expected output:**

```text
Total extracted: 6000
Total loaded: 5800
Failed records: 200
```

**Solution:**

```python
extracted_records = [1000, 2000, 3000]
loaded_records = [950, 1950, 2900]

total_extracted = sum(extracted_records)
total_loaded = sum(loaded_records)

failed_records = total_extracted - total_loaded

print("Total extracted:", total_extracted)
print("Total loaded:", total_loaded)
print("Failed records:", failed_records)
```

## Q19. Identify failed customer records.

Given:

```python
customer_ids = [101, 102, 103, 104, 105]
failed_ids = [102, 104]
```

Identify successful customer IDs.

**Expected output:**

```text
Successful IDs: [101, 103, 105]
```

**Solution:**

```python
customer_ids = [101, 102, 103, 104, 105]
failed_ids = [102, 104]

successful_ids = []

for customer_id in customer_ids:

    if customer_id not in failed_ids:
        successful_ids.append(customer_id)

print("Successful IDs:", successful_ids)
```

## Q20. Find the highest transaction amount.

Given:

```python
transactions = [1500, 2500, 5000, 3200, 4500]
```

**Expected output:**

```text
Highest transaction: 5000
```

**Solution:**

```python
transactions = [1500, 2500, 5000, 3200, 4500]

highest_transaction = max(transactions)

print("Highest transaction:", highest_transaction)
```

---

# IMPORTANT OUTPUT-BASED INTERVIEW QUESTIONS

## Q21. What will be the output?

```python
numbers = [10, 20, 30]

numbers.append([40, 50])

print(len(numbers))
```

**Answer:**

```text
4
```

**Explanation:** `append()` adds the entire `[40, 50]` list as one element.

## Q22. What will be the output?

```python
numbers = [10, 20, 30, 40, 50]

print(numbers[1:4])
```

**Answer:**

```text
[20, 30, 40]
```

**Explanation:** The starting index is included, and the stopping index is excluded.

## Q23. What will be the output?

```python
a = [1, 2, 3]

b = a

b.append(4)

print(a)
```

**Answer:**

```text
[1, 2, 3, 4]
```

**Explanation:** Both variables refer to the same list.

## Q24. What will be the output?

```python
numbers = [10, 20, 30]

result = numbers.pop(1)

print(result)
print(numbers)
```

**Answer:**

```text
20
[10, 30]
```

**Explanation:** `pop(1)` removes and returns the element at index 1.

## Q25. What will be the output?

```python
numbers = [10, 20, 30, 40]

print(numbers[::-1])
```

**Answer:**

```text
[40, 30, 20, 10]
```

**Explanation:** A negative slicing step traverses the list in reverse.

---

# LISTS – FINAL REVISION CHECKLIST

After completing this topic, you should be able to:

- Create lists.
- Access elements using positive and negative indexing.
- Extract values using slicing.
- Update existing elements.
- Add elements using append(), extend() and insert().
- Remove elements using remove(), pop(), del and clear().
- Search using in and index().
- Count duplicate values.
- Sort and reverse lists.
- Copy lists and understand shallow versus deep copies.
- Iterate through lists.
- Process nested lists.
- Calculate totals, averages and record counts.
- Validate columns and identify failed records.

**End of Topic 01 – Python Lists Practice and Solutions**
