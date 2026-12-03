# Python Exception Handling – Try and Except

## 1. What Is an Exception?

An exception is an error detected during program execution that interrupts the normal flow of a program.

Example:

```python
number = 10
result = number / 0
```

Output:

```text
ZeroDivisionError: division by zero
```

Python cannot divide a number by zero, so it raises an exception.

## 2. What Is Exception Handling?

Exception handling allows us to detect and handle runtime errors so that a program can respond appropriately instead of terminating unexpectedly.

Why is it important?

1. Prevent unexpected program termination.
2. Handle invalid input.
3. Handle missing files.
4. Handle database and API errors.
5. Make ETL pipelines more reliable.
6. Provide meaningful error messages.

## 3. Syntax of try and except

```python
try:
    # Code that may produce an exception
    result = 10 / 0

except:
    # Code executed when an exception occurs
    print("Something went wrong")
```

Output:

```text
Something went wrong
```

The `try` block contains code that may fail. The `except` block handles a matching exception.

Avoid using a bare `except` in normal application code because it catches almost every exception, including exceptions that should usually propagate.

## 4. Handling a Specific Exception

It is better to catch the expected exception.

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

## 5. Common Built-in Exceptions

| Exception | Meaning |
|---|---|
| `ZeroDivisionError` | Division by zero |
| `ValueError` | Correct type but invalid value |
| `TypeError` | Operation used with an incompatible type |
| `NameError` | Variable name is not defined |
| `IndexError` | Invalid list or sequence index |
| `KeyError` | Dictionary key does not exist |
| `FileNotFoundError` | File does not exist |
| `PermissionError` | Operation lacks required permission |
| `AttributeError` | Object does not have the requested attribute |
| `ImportError` | Import operation fails |
| `ModuleNotFoundError` | Requested module cannot be found |
| `ZeroDivisionError` | Division by zero |

## 6. Multiple Except Blocks

Different exceptions can be handled separately.

```python
try:
    number = int(input("Enter number: "))
    result = 100 / number

except ValueError:
    print("Enter a valid integer")

except ZeroDivisionError:
    print("Number cannot be zero")
```

For input `0`:

```text
Number cannot be zero
```

For input `abc`:

```text
Enter a valid integer
```

## 7. One Except Block for Multiple Exceptions

You can handle multiple exception types in one block using a tuple.

```python
try:
    number = int("abc")

except (ValueError, TypeError):
    print("Invalid input")
```

## 8. Accessing Exception Details

Use `as` to capture the exception object.

```python
try:
    result = 10 / 0

except ZeroDivisionError as error:
    print("Error:", error)
```

Output:

```text
Error: division by zero
```

This helps when recording error details in logs.

## 9. Exception Hierarchy

Python exceptions are organized into a class hierarchy.

For example:

```text
BaseException
    |
    ├── SystemExit
    ├── KeyboardInterrupt
    └── Exception
          |
          ├── ArithmeticError
          |      └── ZeroDivisionError
          |
          ├── LookupError
          |      ├── IndexError
          |      └── KeyError
          |
          ├── ValueError
          ├── TypeError
          └── OSError
                 ├── FileNotFoundError
                 └── PermissionError
```

Most application errors should be handled using specific subclasses of `Exception`.

Do not normally catch `BaseException`, because it also includes system-exiting exceptions such as `KeyboardInterrupt`.

## 10. Exception Handling in Functions

```python
def divide_numbers(a, b):

    try:
        return a / b

    except ZeroDivisionError:
        return "Cannot divide by zero"

print(divide_numbers(10, 2))
print(divide_numbers(10, 0))
```

Output:

```text
5.0
Cannot divide by zero
```

## 11. Data Engineering Example

During data processing, a record may contain an invalid numeric value.

```python
records = ["100", "200", "abc", "300"]

for record in records:

    try:
        amount = int(record)
        print(amount)

    except ValueError:
        print("Invalid amount:", record)
```

Output:

```text
100
200
Invalid amount: abc
300
```

The invalid record is handled without stopping the remaining loop.

## 12. Best Practices

1. Catch specific exceptions.
2. Do not silently ignore errors.
3. Log useful error details.
4. Keep the `try` block focused on operations that may fail.
5. Avoid unnecessarily broad exception handling.
6. Do not use exceptions as a replacement for ordinary validation.
7. Re-raise an exception when the current function cannot handle it properly.

## 13. Interview Questions and Answers

### Q1. What is an exception?

An exception is an event raised during program execution that interrupts the normal flow.

### Q2. What is exception handling?

A way to respond to runtime errors using constructs such as `try` and `except`.

### Q3. What is the try block?

The block containing code that may raise an exception.

### Q4. What is the except block?

The block that handles a matching exception.

### Q5. What is ZeroDivisionError?

An exception raised when division or modulo operations use a zero divisor.

### Q6. Difference between ValueError and TypeError?

`ValueError` means the value is inappropriate for an operation; `TypeError` means the object type is inappropriate.

### Q7. Can we use multiple except blocks?

Yes. Different exception types can have separate handlers.

### Q8. Can one except handle multiple exceptions?

Yes, by specifying a tuple of exception classes.

### Q9. What does `as error` do?

It assigns the exception object to a variable so its details can be inspected.

### Q10. Why should we avoid bare except?

It catches too broadly and may hide unexpected errors or important system-level exceptions.

### Q11. What is the difference between an error and an exception?

In everyday Python discussions, both terms are often used for failures. More precisely, exceptions are Python objects raised during execution; some failures, such as syntax errors, are detected before normal execution.

### Q12. How is exception handling useful in Data Engineering?

It helps handle invalid records, missing files, API failures and data-processing errors while making failures observable and controlled.

## Quick Revision

- `try` – Code that may fail.
- `except` – Handles a matching exception.
- `as error` – Captures exception details.
- `ValueError` – Invalid value.
- `TypeError` – Invalid type.
- `KeyError` – Missing dictionary key.
- `IndexError` – Invalid sequence index.
- Catch specific exceptions whenever possible.
