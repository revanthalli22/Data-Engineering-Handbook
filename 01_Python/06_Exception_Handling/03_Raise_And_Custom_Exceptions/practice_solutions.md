# Raise and Custom Exceptions – Practice Questions and Solutions

## Beginner Questions

### Q1. Raise a ValueError when age is below 18.

```python
try:
    age = 15

    if age < 18:
        raise ValueError("Age must be at least 18")

except ValueError as error:
    print(error)
```

Output:

```text
Age must be at least 18
```

### Q2. Raise an exception for a negative amount.

```python
try:
    amount = -100

    if amount < 0:
        raise ValueError("Negative amount")

except ValueError as error:
    print(error)
```

Output:

```text
Negative amount
```

### Q3. Create a custom exception.

```python
class InvalidAgeError(Exception):
    pass

try:
    raise InvalidAgeError("Invalid age")

except InvalidAgeError as error:
    print(error)
```

Output:

```text
Invalid age
```

### Q4. Raise an exception inside a function.

```python
def validate_amount(amount):

    if amount < 0:
        raise ValueError("Invalid amount")

    return True

try:
    print(validate_amount(100))

except ValueError as error:
    print(error)
```

Output:

```text
True
```

### Q5. Handle a custom exception.

```python
class InvalidRecordError(Exception):
    pass

try:
    raise InvalidRecordError("Record is invalid")

except InvalidRecordError as error:
    print(error)
```

Output:

```text
Record is invalid
```

## Intermediate Questions

### Q6. Create a custom exception with an ID.

```python
class InvalidRecordError(Exception):

    def __init__(self, record_id, message):
        self.record_id = record_id
        super().__init__(message)

try:
    raise InvalidRecordError(101, "Invalid record")

except InvalidRecordError as error:
    print(error.record_id)
    print(error)
```

Output:

```text
101
Invalid record
```

### Q7. Create two different custom exceptions.

```python
class MissingColumnError(Exception):
    pass

class InvalidAmountError(Exception):
    pass

try:
    raise MissingColumnError("Customer ID missing")

except MissingColumnError as error:
    print(error)
```

Output:

```text
Customer ID missing
```

### Q8. Validate required fields.

```python
class MissingRequiredFieldError(Exception):
    pass

def validate(record):

    if "customer_id" not in record:
        raise MissingRequiredFieldError("Customer ID missing")

    return True

try:
    validate({"name": "Rahul"})

except MissingRequiredFieldError as error:
    print(error)
```

Output:

```text
Customer ID missing
```

### Q9. Raise and catch an invalid configuration.

```python
class InvalidConfigurationError(Exception):
    pass

batch_size = 0

try:

    if batch_size <= 0:
        raise InvalidConfigurationError("Invalid batch size")

except InvalidConfigurationError as error:
    print(error)
```

Output:

```text
Invalid batch size
```

### Q10. Re-raise an exception.

```python
try:
    int("abc")

except ValueError:
    print("Logging error")
    raise
```

Output:

```text
Logging error
```

The original `ValueError` then propagates and displays its traceback.

## Data Engineering Questions

### Q11. Validate a customer record.

```python
class DataQualityError(Exception):
    pass

def validate_customer(record):

    if record.get("customer_id") is None:
        raise DataQualityError("Customer ID is required")

    return True

try:
    print(validate_customer({"customer_id": 101}))

except DataQualityError as error:
    print(error)
```

Output:

```text
True
```

### Q12. Validate sales records.

```python
class InvalidSalesAmountError(Exception):
    pass

records = [
    {"id": 101, "amount": 1000},
    {"id": 102, "amount": -500}
]

for record in records:

    try:

        if record["amount"] < 0:
            raise InvalidSalesAmountError(
                f"Invalid amount for {record['id']}"
            )

        print("Valid:", record["id"])

    except InvalidSalesAmountError as error:
        print(error)
```

Output:

```text
Valid: 101
Invalid amount for 102
```

### Q13. Create an exception for missing source columns.

```python
class MissingColumnError(Exception):
    pass

record = {
    "customer_id": 101,
    "name": "Rahul"
}

required_columns = ["customer_id", "name", "email"]

try:

    for column in required_columns:

        if column not in record:
            raise MissingColumnError(
                f"Missing column: {column}"
            )

except MissingColumnError as error:
    print(error)
```

Output:

```text
Missing column: email
```

### Q14. Validate batch size and return the configuration.

```python
class InvalidConfigurationError(Exception):
    pass

def validate_config(config):

    batch_size = config.get("batch_size")

    if not isinstance(batch_size, int) or batch_size <= 0:
        raise InvalidConfigurationError(
            "Batch size must be a positive integer"
        )

    return batch_size

try:
    print(validate_config({"batch_size": 1000}))

except InvalidConfigurationError as error:
    print(error)
```

Output:

```text
1000
```

## Interview Questions and Answers

1. **What is raise?**  
   A keyword used to explicitly raise an exception.

2. **What is a custom exception?**  
   A developer-defined exception class for an application-specific error.

3. **How do you create a custom exception?**  
   Inherit a class from `Exception` or a suitable exception subclass.

4. **Why inherit from Exception?**  
   It integrates the custom exception into Python's application exception hierarchy.

5. **What is re-raising?**  
   Raising the currently handled exception again with `raise`.

6. **What is exception chaining?**  
   Linking a new exception to an original exception using `raise ... from ...`.

7. **Can a custom exception contain additional data?**  
   Yes, such as record ID, source name or error code.

8. **Difference between raise and except?**  
   `raise` generates or propagates an exception; `except` handles it.

9. **Should we create a custom exception for every error?**  
   No. Use built-in exceptions when they are sufficiently descriptive.

10. **Give an ETL example of a custom exception.**  
    Raise `MissingRequiredFieldError` when a required field is missing from an incoming record.

## Revision Challenge

Create a custom exception called `InvalidOrderError` and validate:
- `order_id` must exist.
- `amount` must be greater than zero.
- Valid orders should be printed.
- Invalid orders should display an error.

Expected output:

```text
Valid order: 101
Invalid order: 102 - Amount must be positive
Invalid order: 103 - Order ID is missing
```

Solution:

```python
class InvalidOrderError(Exception):
    pass


def validate_order(order):

    if order.get("order_id") is None:
        raise InvalidOrderError("Order ID is missing")

    if order.get("amount", 0) <= 0:
        raise InvalidOrderError("Amount must be positive")

    return True


orders = [
    {"order_id": 101, "amount": 1000},
    {"order_id": 102, "amount": -500},
    {"amount": 2000}
]

for order in orders:

    try:
        validate_order(order)
        print("Valid order:", order["order_id"])

    except InvalidOrderError as error:
        print(
            f"Invalid order: {order.get('order_id', 'Unknown')} - {error}"
        )
```
