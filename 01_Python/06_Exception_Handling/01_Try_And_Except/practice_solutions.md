# Try and Except – Practice Questions and Solutions

## Beginner Questions

### Q1. Handle division by zero.

```python
try:
    result = 10 / 0

except ZeroDivisionError:
    print("Cannot divide by zero")
```

Output:

```text
Cannot divide by zero
```

### Q2. Handle invalid integer conversion.

```python
try:
    number = int("abc")

except ValueError:
    print("Invalid integer")
```

Output:

```text
Invalid integer
```

### Q3. Handle an invalid list index.

```python
numbers = [10, 20, 30]

try:
    print(numbers[5])

except IndexError:
    print("Index does not exist")
```

Output:

```text
Index does not exist
```

### Q4. Handle a missing dictionary key.

```python
employee = {"id": 101}

try:
    print(employee["name"])

except KeyError:
    print("Name not found")
```

Output:

```text
Name not found
```

### Q5. Capture exception details.

```python
try:
    result = 10 / 0

except ZeroDivisionError as error:
    print(error)
```

Output:

```text
division by zero
```

## Intermediate Questions

### Q6. Handle multiple exception types.

```python
try:
    number = int("abc")
    result = 100 / number

except ValueError:
    print("Invalid integer")

except ZeroDivisionError:
    print("Cannot divide by zero")
```

Output:

```text
Invalid integer
```

### Q7. Handle multiple exceptions in one block.

```python
try:
    number = int("abc")

except (ValueError, TypeError):
    print("Invalid input")
```

Output:

```text
Invalid input
```

### Q8. Handle an exception inside a function.

```python
def divide(a, b):

    try:
        return a / b

    except ZeroDivisionError:
        return "Invalid division"

print(divide(20, 5))
print(divide(20, 0))
```

Output:

```text
4.0
Invalid division
```

### Q9. Continue processing after an invalid record.

```python
values = ["10", "20", "abc", "40"]

for value in values:

    try:
        print(int(value))

    except ValueError:
        print("Invalid:", value)
```

Output:

```text
10
20
Invalid: abc
40
```

### Q10. Handle a missing file.

```python
try:
    with open("missing.txt", "r", encoding="utf-8") as file:
        print(file.read())

except FileNotFoundError:
    print("File not found")
```

Output:

```text
File not found
```

## Data Engineering Questions

### Q11. Process records with invalid amounts.

```python
records = [
    {"id": 101, "amount": "1000"},
    {"id": 102, "amount": "abc"},
    {"id": 103, "amount": "2000"}
]

for record in records:

    try:
        amount = int(record["amount"])
        print(record["id"], amount)

    except ValueError:
        print("Invalid amount for:", record["id"])
```

Output:

```text
101 1000
Invalid amount for: 102
103 2000
```

### Q12. Calculate total from valid records.

```python
amounts = ["100", "200", "abc", "300"]

total = 0

for value in amounts:

    try:
        total += int(value)

    except ValueError:
        print("Skipped:", value)

print("Total:", total)
```

Output:

```text
Skipped: abc
Total: 600
```

### Q13. Handle missing fields in source records.

```python
records = [
    {"id": 101, "name": "Rahul"},
    {"id": 102},
    {"id": 103, "name": "Anu"}
]

for record in records:

    try:
        print(record["name"])

    except KeyError:
        print("Name missing for:", record["id"])
```

Output:

```text
Rahul
Name missing for: 102
Anu
```

### Q14. Count valid and invalid records.

```python
records = ["100", "200", "abc", "300", "xyz"]

valid_count = 0
invalid_count = 0

for record in records:

    try:
        int(record)
        valid_count += 1

    except ValueError:
        invalid_count += 1

print("Valid:", valid_count)
print("Invalid:", invalid_count)
```

Output:

```text
Valid: 3
Invalid: 2
```

## Interview Questions and Answers

1. **What is an exception?**  
   A runtime event that interrupts normal program execution.

2. **What is try?**  
   A block containing code that may raise an exception.

3. **What is except?**  
   A block that handles a matching exception.

4. **What is ValueError?**  
   An exception raised when an operation receives a value of the correct general type but an inappropriate value.

5. **What is TypeError?**  
   An exception raised when an operation is applied to an incompatible type.

6. **What is KeyError?**  
   An exception raised when a requested dictionary key is missing.

7. **What is IndexError?**  
   An exception raised when a sequence index is out of range.

8. **Can we have multiple except blocks?**  
   Yes.

9. **Can we handle multiple exceptions in one block?**  
   Yes, using a tuple of exception classes.

10. **What does `as error` mean?**  
    It stores the exception object in a variable.

11. **Why avoid bare except?**  
    It can hide unexpected errors and catch exceptions that should not normally be handled by application code.

12. **How is exception handling used in ETL?**  
    It handles invalid records, missing files, conversion errors and processing failures.

## Revision Challenge

Process a list of sales amounts:
- Convert valid values to integers.
- Skip invalid values.
- Calculate total.
- Count valid and invalid records.

Expected output:

```text
Total: 600
Valid records: 3
Invalid records: 1
```

Solution:

```python
amounts = ["100", "200", "abc", "300"]

total = 0
valid_count = 0
invalid_count = 0

for value in amounts:

    try:
        amount = int(value)
        total += amount
        valid_count += 1

    except ValueError:
        invalid_count += 1

print("Total:", total)
print("Valid records:", valid_count)
print("Invalid records:", invalid_count)
```
