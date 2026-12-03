# Function Basics – Practice Questions and Solutions

Each question includes its solution and expected output.

## Beginner Level

### Question 1: Create a function that prints Hello Python.

Solution:

```python
def greet():
    print("Hello Python")

greet()
```

Output:

```text
Hello Python
```

### Question 2: Create a function that prints your name.

```python
def display_name():
    print("Revanth")

display_name()
```

Output:

```text
Revanth
```

### Question 3: Create a function that accepts a name and prints a greeting.

```python
def greet(name):
    print("Hello", name)

greet("Revanth")
```

Output:

```text
Hello Revanth
```

### Question 4: Create a function to add two numbers.

```python
def add(a, b):
    print(a + b)

add(10, 20)
```

Output:

```text
30
```

### Question 5: Create a function to subtract two numbers.

```python
def subtract(a, b):
    return a - b

print(subtract(50, 20))
```

Output:

```text
30
```

### Question 6: Create a function to check even or odd.

```python
def check_number(number):
    if number % 2 == 0:
        print("Even")
    else:
        print("Odd")

check_number(8)
```

Output:

```text
Even
```

### Question 7: Create a function to calculate square.

```python
def square(number):
    return number * number

print(square(5))
```

Output:

```text
25
```

### Question 8: Create a function to print numbers from 1 to 5.

```python
def print_numbers():
    for number in range(1, 6):
        print(number)

print_numbers()
```

Output:

```text
1
2
3
4
5
```

## Intermediate Level

### Question 9: Create a function to find the largest of two numbers.

```python
def largest(a, b):
    if a > b:
        return a
    return b

print(largest(25, 40))
```

Output:

```text
40
```

### Question 10: Create a function to calculate the average.

```python
def average(numbers):
    return sum(numbers) / len(numbers)

print(average([10, 20, 30]))
```

Output:

```text
20.0
```

### Question 11: Create a function to count records in a list.

```python
def count_records(records):
    return len(records)

print(count_records(["A", "B", "C"]))
```

Output:

```text
3
```

### Question 12: Create a function to calculate total sales.

```python
def total_sales(sales):
    total = 0

    for amount in sales:
        total += amount

    return total

print(total_sales([1000, 2000, 3000]))
```

Output:

```text
6000
```

### Question 13: Create a function to convert text to uppercase.

```python
def convert_upper(text):
    return text.upper()

print(convert_upper("data engineering"))
```

Output:

```text
DATA ENGINEERING
```

### Question 14: Create a function to count even numbers.

```python
def count_even(numbers):
    count = 0

    for number in numbers:
        if number % 2 == 0:
            count += 1

    return count

print(count_even([1, 2, 3, 4, 5, 6]))
```

Output:

```text
3
```

### Question 15: Create a function to filter positive numbers.

```python
def positive_numbers(numbers):
    result = []

    for number in numbers:
        if number > 0:
            result.append(number)

    return result

print(positive_numbers([-2, 5, -1, 8, 0]))
```

Output:

```text
[5, 8]
```

## Data Engineering Practice

### Question 16: Calculate the total amount of an order.

```python
def calculate_order_total(items):
    total = 0

    for item in items:
        total += item["price"]

    return total

orders = [
    {"item": "Laptop", "price": 50000},
    {"item": "Mouse", "price": 1000},
    {"item": "Keyboard", "price": 2000}
]

print(calculate_order_total(orders))
```

Output:

```text
53000
```

### Question 17: Validate mandatory customer fields.

```python
def validate_customer(customer):
    if not customer.get("customer_id"):
        return "Invalid"

    if not customer.get("customer_name"):
        return "Invalid"

    return "Valid"

customer = {
    "customer_id": 101,
    "customer_name": "Rahul"
}

print(validate_customer(customer))
```

Output:

```text
Valid
```

### Question 18: Count successful records.

```python
def count_success(records):
    count = 0

    for record in records:
        if record["status"] == "SUCCESS":
            count += 1

    return count

records = [
    {"id": 1, "status": "SUCCESS"},
    {"id": 2, "status": "FAILED"},
    {"id": 3, "status": "SUCCESS"}
]

print(count_success(records))
```

Output:

```text
2
```

### Question 19: Calculate total revenue by a reusable function.

```python
def calculate_revenue(records):
    return sum(record["amount"] for record in records)

records = [
    {"amount": 1000},
    {"amount": 2000},
    {"amount": 3000}
]

print(calculate_revenue(records))
```

Output:

```text
6000
```

### Question 20: Remove duplicate records.

```python
def remove_duplicates(records):
    return list(dict.fromkeys(records))

data = [101, 102, 101, 103, 102]

print(remove_duplicates(data))
```

Output:

```text
[101, 102, 103]
```

## Interview Questions

1. What is a function?
2. Why do we use functions?
3. What is the difference between a function parameter and argument?
4. Can we call a function multiple times?
5. Can functions return lists or dictionaries?
6. Can a function call another function?
7. What happens if a function has no return statement?
8. What is the purpose of `if __name__ == "__main__"`?
9. How do functions help in ETL pipelines?
10. Why should we avoid repeating transformation logic?

## Revision Challenge

Write a function that accepts a list of transaction dictionaries and returns the total amount of transactions whose status is `SUCCESS`.

Example input:

```python
transactions = [
    {"amount": 1000, "status": "SUCCESS"},
    {"amount": 2000, "status": "FAILED"},
    {"amount": 3000, "status": "SUCCESS"}
]
```

Expected output:

```text
4000
```

Solution:

```python
def calculate_successful_amount(transactions):
    total = 0

    for transaction in transactions:
        if transaction["status"] == "SUCCESS":
            total += transaction["amount"]

    return total

print(calculate_successful_amount(transactions))
```
