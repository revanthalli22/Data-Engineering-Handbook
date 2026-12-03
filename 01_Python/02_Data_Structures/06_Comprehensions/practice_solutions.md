# Python Comprehensions – Practice Questions and Solutions

Every question includes the answer, code and expected output.

---

# Section 1 – Beginner Level

## Q1. Create a list of squares from 1 to 5 using list comprehension.

**Solution:**

```python
squares = [number ** 2 for number in range(1, 6)]

print(squares)
```

**Output:**

```text
[1, 4, 9, 16, 25]
```

## Q2. Create a list of even numbers from 1 to 10.

**Solution:**

```python
even_numbers = [
    number
    for number in range(1, 11)
    if number % 2 == 0
]

print(even_numbers)
```

**Output:**

```text
[2, 4, 6, 8, 10]
```

## Q3. Convert all names to uppercase.

**Solution:**

```python
names = ["arun", "ravi", "priya"]

result = [name.upper() for name in names]

print(result)
```

**Output:**

```text
['ARUN', 'RAVI', 'PRIYA']
```

## Q4. Create a list containing the lengths of each word.

**Solution:**

```python
words = ["Python", "SQL", "PySpark"]

lengths = [len(word) for word in words]

print(lengths)
```

**Output:**

```text
[6, 3, 7]
```

## Q5. Filter numbers greater than 5.

**Solution:**

```python
numbers = [2, 5, 7, 9, 3, 8]

result = [number for number in numbers if number > 5]

print(result)
```

**Output:**

```text
[7, 9, 8]
```

## Q6. Create a list that labels numbers as even or odd.

**Solution:**

```python
numbers = [1, 2, 3, 4, 5]

result = [
    "Even" if number % 2 == 0 else "Odd"
    for number in numbers
]

print(result)
```

**Output:**

```text
['Odd', 'Even', 'Odd', 'Even', 'Odd']
```

## Q7. Extract all vowels from a word.

**Solution:**

```python
word = "pythonprogramming"

vowels = [
    character
    for character in word
    if character in "aeiou"
]

print(vowels)
```

**Output:**

```text
['o', 'o', 'a', 'i']
```

## Q8. Create a set of unique numbers using set comprehension.

**Solution:**

```python
numbers = [1, 2, 2, 3, 3, 4, 5]

result = {number for number in numbers}

print(result)
```

**Output:**

```text
{1, 2, 3, 4, 5}
```

---

# Section 2 – Intermediate Level

## Q9. Create a dictionary containing numbers and their squares.

**Solution:**

```python
result = {
    number: number ** 2
    for number in range(1, 6)
}

print(result)
```

**Output:**

```text
{1: 1, 2: 4, 3: 9, 4: 16, 5: 25}
```

## Q10. Create a dictionary containing only even numbers and their squares.

**Solution:**

```python
numbers = [1, 2, 3, 4, 5, 6]

result = {
    number: number ** 2
    for number in numbers
    if number % 2 == 0
}

print(result)
```

**Output:**

```text
{2: 4, 4: 16, 6: 36}
```

## Q11. Extract names from a list of dictionaries.

**Solution:**

```python
employees = [
    {"name": "Arun", "salary": 40000},
    {"name": "Ravi", "salary": 35000},
    {"name": "Priya", "salary": 45000}
]

names = [
    employee["name"]
    for employee in employees
]

print(names)
```

**Output:**

```text
['Arun', 'Ravi', 'Priya']
```

## Q12. Filter employees whose salary is greater than 40000.

**Solution:**

```python
employees = [
    {"name": "Arun", "salary": 40000},
    {"name": "Ravi", "salary": 35000},
    {"name": "Priya", "salary": 45000}
]

result = [
    employee
    for employee in employees
    if employee["salary"] > 40000
]

print(result)
```

**Output:**

```text
[{'name': 'Priya', 'salary': 45000}]
```

## Q13. Flatten a nested list using list comprehension.

**Solution:**

```python
matrix = [
    [1, 2],
    [3, 4],
    [5, 6]
]

result = [
    number
    for row in matrix
    for number in row
]

print(result)
```

**Output:**

```text
[1, 2, 3, 4, 5, 6]
```

## Q14. Create a dictionary from two lists.

**Solution:**

```python
keys = ["name", "age", "city"]
values = ["Arun", 25, "Chennai"]

result = {
    key: value
    for key, value in zip(keys, values)
}

print(result)
```

**Output:**

```text
{'name': 'Arun', 'age': 25, 'city': 'Chennai'}
```

## Q15. Increase all employee salaries by 10%.

**Solution:**

```python
salaries = {
    "Arun": 40000,
    "Ravi": 35000,
    "Priya": 45000
}

updated = {
    name: salary * 1.10
    for name, salary in salaries.items()
}

print(updated)
```

**Output:**

```text
{'Arun': 44000.0, 'Ravi': 38500.0, 'Priya': 49500.0}
```

## Q16. Extract all product names from nested orders.

**Solution:**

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

products = [
    item["product"]
    for order in orders
    for item in order["items"]
]

print(products)
```

**Output:**

```text
['Laptop', 'Mouse', 'Keyboard']
```

---

# Section 3 – Challenging Level

## Q17. Create a list of squares only for numbers divisible by 3.

**Solution:**

```python
numbers = range(1, 16)

result = [
    number ** 2
    for number in numbers
    if number % 3 == 0
]

print(result)
```

**Output:**

```text
[9, 36, 81, 144, 225]
```

## Q18. Create a dictionary of employee names and salary labels.

Employees earning 40000 or more receive the label `"High"`. Others receive `"Normal"`.

**Solution:**

```python
employees = {
    "Arun": 40000,
    "Ravi": 35000,
    "Priya": 45000
}

result = {
    name: "High" if salary >= 40000 else "Normal"
    for name, salary in employees.items()
}

print(result)
```

**Output:**

```text
{'Arun': 'High', 'Ravi': 'Normal', 'Priya': 'High'}
```

## Q19. Find unique characters in a string using set comprehension.

**Solution:**

```python
word = "programming"

result = {
    character
    for character in word
}

print(result)
```

**Output (order may vary):**

```text
{'p', 'r', 'o', 'g', 'a', 'm', 'i', 'n'}
```

## Q20. Extract all numbers greater than 3 from a nested list.

**Solution:**

```python
matrix = [
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
]

result = [
    number
    for row in matrix
    for number in row
    if number > 3
]

print(result)
```

**Output:**

```text
[4, 5, 6, 7, 8, 9]
```

## Q21. Use a generator expression to calculate the sum of squares.

**Solution:**

```python
numbers = [1, 2, 3, 4, 5]

result = sum(number ** 2 for number in numbers)

print(result)
```

**Output:**

```text
55
```

---

# Section 4 – Data Engineering Use Cases

## Q22. Extract customer IDs from API records.

**Solution:**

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

**Output:**

```text
[101, 102, 103]
```

**Explanation:** This is useful when extracting primary keys from API responses for validation or downstream transformations.

## Q23. Filter active customers from an API response.

**Solution:**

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

**Output:**

```text
[
    {'customer_id': 101, 'status': 'active'},
    {'customer_id': 103, 'status': 'active'}
]
```

## Q24. Build a customer lookup dictionary.

**Solution:**

```python
customers = [
    {"customer_id": 101, "name": "Arun"},
    {"customer_id": 102, "name": "Ravi"},
    {"customer_id": 103, "name": "Priya"}
]

customer_lookup = {
    customer["customer_id"]: customer["name"]
    for customer in customers
}

print(customer_lookup)
```

**Output:**

```text
{101: 'Arun', 102: 'Ravi', 103: 'Priya'}
```

**Explanation:** This creates a key-value mapping from customer ID to customer name.

## Q25. Extract unique columns from source records.

**Solution:**

```python
source_records = [
    {"customer_id": 101, "name": "Arun"},
    {"customer_id": 102, "name": "Ravi"},
    {"customer_id": 103, "city": "Chennai"}
]

columns = {
    column
    for record in source_records
    for column in record.keys()
}

print(columns)
```

**Output (order may vary):**

```text
{'customer_id', 'name', 'city'}
```

**Explanation:** This is a simple schema discovery technique. It identifies all distinct keys present in a collection of records.

## Q26. Transform source records into target records.

**Solution:**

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

**Output:**

```text
[
    {'customer_id': 101, 'customer_name': 'Arun'},
    {'customer_id': 102, 'customer_name': 'Ravi'}
]
```

**Explanation:** This demonstrates column renaming and record transformation.

## Q27. Calculate the total order amount using a generator expression.

**Solution:**

```python
orders = [
    {"order_id": 1, "amount": 500},
    {"order_id": 2, "amount": 300},
    {"order_id": 3, "amount": 700}
]

total = sum(order["amount"] for order in orders)

print(total)
```

**Output:**

```text
1500
```

**Explanation:** The generator expression supplies each amount to `sum()` without first creating a separate list of amounts.

---

# Section 5 – Output-Based Interview Questions

## Q28. What is the output?

```python
numbers = [1, 2, 3, 4]

result = [number * 2 for number in numbers]

print(result)
```

**Answer:**

```text
[2, 4, 6, 8]
```

## Q29. What is the output?

```python
numbers = [1, 2, 3, 4, 5]

result = [
    number
    for number in numbers
    if number > 3
]

print(result)
```

**Answer:**

```text
[4, 5]
```

## Q30. What is the output?

```python
numbers = [1, 2, 3]

result = [
    "Even" if number % 2 == 0 else "Odd"
    for number in numbers
]

print(result)
```

**Answer:**

```text
['Odd', 'Even', 'Odd']
```

## Q31. What is the output?

```python
numbers = [1, 2, 2, 3, 3]

result = {number for number in numbers}

print(result)
```

**Answer:**

```text
{1, 2, 3}
```

Explanation: Set comprehension removes duplicates.

## Q32. What is the output?

```python
numbers = [1, 2, 3]

result = {
    number: number ** 2
    for number in numbers
}

print(result)
```

**Answer:**

```text
{1: 1, 2: 4, 3: 9}
```

## Q33. What is the output?

```python
matrix = [
    [1, 2],
    [3, 4]
]

result = [
    number
    for row in matrix
    for number in row
]

print(result)
```

**Answer:**

```text
[1, 2, 3, 4]
```

## Q34. What is the output?

```python
numbers = [1, 2, 3]

result = (number * 2 for number in numbers)

print(list(result))
```

**Answer:**

```text
[2, 4, 6]
```

Explanation: The generator produces values as it is iterated.

---

# Final Revision Checklist

- [ ] I understand what comprehensions are.
- [ ] I can write list comprehensions.
- [ ] I can filter elements using `if`.
- [ ] I understand `if-else` inside a comprehension.
- [ ] I can write nested list comprehensions.
- [ ] I can create sets using set comprehension.
- [ ] I can create dictionaries using dictionary comprehension.
- [ ] I can iterate over dictionary `.items()`.
- [ ] I understand generator expressions.
- [ ] I can process nested lists and dictionaries using comprehensions.
- [ ] I can extract fields from API records.
- [ ] I can filter and transform Data Engineering records.
- [ ] I understand when a normal loop is clearer.

**Module completion target:** You should be able to convert simple loops into list, set and dictionary comprehensions, and use them to transform lists of dictionaries and nested API records.
