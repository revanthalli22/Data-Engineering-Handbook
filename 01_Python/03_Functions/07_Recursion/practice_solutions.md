# Recursion – Practice Solutions

## Beginner Questions

### 1. Create a countdown function.

```python
def countdown(number):
    if number == 0:
        print("Done")
        return

    print(number)
    countdown(number - 1)

countdown(3)
```

Output:

```text
3
2
1
Done
```

### 2. Calculate factorial.

```python
def factorial(number):
    if number == 0 or number == 1:
        return 1

    return number * factorial(number - 1)

print(factorial(5))
```

Output:

```text
120
```

### 3. Calculate the sum of numbers from 1 to n.

```python
def total(number):
    if number == 0:
        return 0

    return number + total(number - 1)

print(total(5))
```

Output:

```text
15
```

### 4. Calculate power recursively.

```python
def power(base, exponent):
    if exponent == 0:
        return 1

    return base * power(base, exponent - 1)

print(power(2, 3))
```

Output:

```text
8
```

### 5. Reverse a string using recursion.

```python
def reverse(text):
    if text == "":
        return ""

    return reverse(text[1:]) + text[0]

print(reverse("python"))
```

Output:

```text
nohtyp
```

## Intermediate Questions

### 6. Calculate Fibonacci.

```python
def fibonacci(number):
    if number <= 1:
        return number

    return fibonacci(number - 1) + fibonacci(number - 2)

print(fibonacci(6))
```

Output:

```text
8
```

### 7. Count list elements recursively.

```python
def count_items(items):
    if not items:
        return 0

    return 1 + count_items(items[1:])

print(count_items([10, 20, 30, 40]))
```

Output:

```text
4
```

### 8. Calculate sum of a list recursively.

```python
def total(numbers):
    if not numbers:
        return 0

    return numbers[0] + total(numbers[1:])

print(total([10, 20, 30]))
```

Output:

```text
60
```

### 9. Find the maximum value recursively.

```python
def maximum(numbers):
    if len(numbers) == 1:
        return numbers[0]

    rest = maximum(numbers[1:])

    return numbers[0] if numbers[0] > rest else rest

print(maximum([10, 50, 20, 40]))
```

Output:

```text
50
```

### 10. Flatten a nested list.

```python
def flatten(data):
    result = []

    for item in data:
        if isinstance(item, list):
            result.extend(flatten(item))
        else:
            result.append(item)

    return result

print(flatten([1, [2, 3], [4, [5]]]))
```

Output:

```text
[1, 2, 3, 4, 5]
```

## Data Engineering Questions

### 11. Traverse nested JSON-like data.

```python
def display_keys(data):
    if isinstance(data, dict):
        for key, value in data.items():
            print(key)
            display_keys(value)

data = {
    "customer": {
        "address": {
            "city": "Chennai"
        }
    }
}

display_keys(data)
```

Output:

```text
customer
address
city
```

### 12. Search for a value in nested lists.

```python
def find_value(data, target):
    if not isinstance(data, list):
        return data == target

    for item in data:
        if find_value(item, target):
            return True

    return False

values = [1, [2, 3], [4, [5, 6]]]

print(find_value(values, 5))
```

Output:

```text
True
```

### 13. Count nested records.

```python
def count_records(data):
    count = 0

    for item in data:
        if isinstance(item, list):
            count += count_records(item)
        else:
            count += 1

    return count

data = [1, [2, 3], [4, [5]]]

print(count_records(data))
```

Output:

```text
5
```

## Interview Questions

1. What is recursion?
2. Explain base case and recursive case.
3. Why is a base case necessary?
4. What is factorial?
5. What is Fibonacci?
6. How does recursion use memory?
7. What is RecursionError?
8. What is the difference between recursion and iteration?
9. Why is simple recursive Fibonacci inefficient?
10. How can recursion help process nested JSON?

## Revision Challenge

Write a recursive function that flattens this nested list:

```python
data = [1, [2, 3], [4, [5, 6]]]
```

Expected output:

```text
[1, 2, 3, 4, 5, 6]
```

Solution:

```python
def flatten(data):
    result = []

    for item in data:
        if isinstance(item, list):
            result.extend(flatten(item))
        else:
            result.append(item)

    return result

data = [1, [2, 3], [4, [5, 6]]]

print(flatten(data))
```
