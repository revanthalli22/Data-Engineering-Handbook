# Python Exception Handling – Raise and Custom Exceptions

## 1. What Is raise?

Python's `raise` keyword is used to explicitly raise an exception.

Until now, we handled exceptions raised automatically by Python. With `raise`, we can generate an exception when our own validation or business rules fail.

Example:

```python
age = 15

if age < 18:
    raise ValueError("Age must be at least 18")
```

Output:

```text
ValueError: Age must be at least 18
```

## 2. Why Use raise?

Use `raise` when:
- Input values are invalid.
- Required fields are missing.
- Business rules are violated.
- Configuration values are incorrect.
- Data quality checks fail.

## 3. Raising Built-in Exceptions

Python provides several built-in exceptions that you can raise.

### ValueError

```python
amount = -100

if amount < 0:
    raise ValueError("Amount cannot be negative")
```

### TypeError

```python
amount = "100"

if not isinstance(amount, (int, float)):
    raise TypeError("Amount must be numeric")
```

### FileNotFoundError

```python
import os

file_path = "sales.csv"

if not os.path.exists(file_path):
    raise FileNotFoundError("Sales file not found")
```

Choose an exception type that describes the problem accurately.

## 4. Raise an Exception Inside a Function

```python
def validate_amount(amount):

    if amount < 0:
        raise ValueError("Amount cannot be negative")

    return True

print(validate_amount(100))
```

Output:

```text
True
```

Calling `validate_amount(-100)` raises `ValueError`.

## 5. Handling a Raised Exception

An exception raised by our code can be handled using `try` and `except`.

```python
def validate_amount(amount):

    if amount < 0:
        raise ValueError("Negative amount")

try:
    validate_amount(-100)

except ValueError as error:
    print(error)
```

Output:

```text
Negative amount
```

## 6. Re-Raising an Exception

Sometimes a function catches an exception only to log or inspect it, then passes it to the caller.

Use `raise` without an exception argument inside an active exception handler.

```python
try:
    number = int("abc")

except ValueError:
    print("Logging conversion failure")
    raise
```

The original `ValueError` continues propagating.

## 7. What Is a Custom Exception?

A custom exception is an exception class created by the developer to represent a specific application or business error.

Custom exceptions normally inherit from `Exception` or one of its appropriate subclasses.

Example:

```python
class InvalidAgeError(Exception):
    pass
```

Usage:

```python
age = 15

if age < 18:
    raise InvalidAgeError("Age must be at least 18")
```

## 8. Custom Exception With a Message

```python
class InsufficientBalanceError(Exception):
    pass

def withdraw(balance, amount):

    if amount > balance:
        raise InsufficientBalanceError("Insufficient balance")

    return balance - amount

try:
    print(withdraw(1000, 1500))

except InsufficientBalanceError as error:
    print(error)
```

Output:

```text
Insufficient balance
```

## 9. Multiple Custom Exceptions

```python
class InvalidRecordError(Exception):
    pass

class MissingColumnError(Exception):
    pass
```

These classes represent different application errors and can be handled independently.

## 10. Custom Exceptions for Data Engineering

Example: A required source field is missing.

```python
class MissingRequiredFieldError(Exception):
    pass

def validate_record(record):

    if "customer_id" not in record:
        raise MissingRequiredFieldError(
            "customer_id is required"
        )

validate_record({"name": "Rahul"})
```

This raises:

```text
MissingRequiredFieldError: customer_id is required
```

## 11. Custom Exception With Additional Information

A custom exception can store useful attributes.

```python
class InvalidRecordError(Exception):

    def __init__(self, record_id, message):
        self.record_id = record_id

        super().__init__(message)
```

Usage:

```python
try:
    raise InvalidRecordError(101, "Invalid customer record")

except InvalidRecordError as error:
    print(error.record_id)
    print(error)
```

Output:

```text
101
Invalid customer record
```

## 12. Exception Chaining

Exception chaining connects a new exception to the original exception.

Use `raise ... from ...` when translating one exception into another.

```python
try:
    number = int("abc")

except ValueError as error:
    raise RuntimeError("Data conversion failed") from error
```

The `RuntimeError` has the original `ValueError` as its cause.

This is useful when you want to expose an application-level error while preserving the original failure details.

## 13. Best Practices

1. Use built-in exceptions when they describe the problem accurately.
2. Create custom exceptions for meaningful application-specific failures.
3. Inherit custom exceptions from `Exception`.
4. Provide clear error messages.
5. Avoid raising generic exceptions unnecessarily.
6. Do not use exceptions as normal control flow.
7. Preserve the original exception when translating errors.

## 14. Interview Questions and Answers

### Q1. What is raise?

A keyword used to explicitly raise an exception.

### Q2. Why use raise?

To enforce validation rules and signal errors when application conditions are not satisfied.

### Q3. What is a custom exception?

A developer-defined exception class representing a specific application error.

### Q4. How do you create a custom exception?

Create a class that inherits from `Exception` or an appropriate exception subclass.

### Q5. Why inherit from Exception?

It makes the custom exception part of Python's standard application exception hierarchy.

### Q6. Can we handle custom exceptions?

Yes. Use a matching `except` block.

### Q7. What is re-raising?

Raising the currently handled exception again using `raise`.

### Q8. What is exception chaining?

Linking a new exception to the original exception, commonly using `raise NewError(...) from error`.

### Q9. Can a custom exception have attributes?

Yes. It can store record IDs, source names, error codes and other useful details.

### Q10. Give a Data Engineering example.

A custom `MissingRequiredFieldError` can be raised when an incoming source record does not contain a required column.

### Q11. Difference between raise and except?

`raise` generates or propagates an exception; `except` handles a matching exception.

### Q12. Should we use custom exceptions for every error?

No. Use built-in exceptions where they are sufficient and custom exceptions when application-specific meaning is useful.

## Quick Revision

- `raise` – Explicitly raise an exception.
- `raise` inside an except block – Re-raise the active exception.
- Custom exception – Developer-defined exception class.
- Inherit from `Exception`.
- `raise ... from ...` – Exception chaining.
