# Exception Handling Use Cases – Practice Questions and Solutions

## Beginner Questions

### Q1. Handle a missing file.

```python
try:
    with open("missing.csv", "r", encoding="utf-8") as file:
        print(file.read())

except FileNotFoundError:
    print("Source file not found")
```

Output:

```text
Source file not found
```

### Q2. Handle invalid numeric data.

```python
values = ["100", "abc", "200"]

for value in values:

    try:
        print(int(value))

    except ValueError:
        print("Invalid:", value)
```

Output:

```text
100
Invalid: abc
200
```

### Q3. Handle invalid JSON.

```python
import json

try:
    data = json.loads('{"id": 101,}')

except json.JSONDecodeError:
    print("Invalid JSON")
```

Output:

```text
Invalid JSON
```

### Q4. Handle missing dictionary keys.

```python
record = {"id": 101}

try:
    print(record["name"])

except KeyError:
    print("Name field missing")
```

Output:

```text
Name field missing
```

### Q5. Use get() for optional fields.

```python
record = {"id": 101}

print(record.get("email", "Not Available"))
```

Output:

```text
Not Available
```

## Intermediate Questions

### Q6. Separate valid and invalid records.

```python
records = ["100", "abc", "200", "xyz"]

valid = []
invalid = []

for record in records:

    try:
        valid.append(int(record))

    except ValueError:
        invalid.append(record)

print("Valid:", valid)
print("Invalid:", invalid)
```

Output:

```text
Valid: [100, 200]
Invalid: ['abc', 'xyz']
```

### Q7. Count valid and invalid records.

```python
records = ["100", "abc", "200", "xyz"]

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
Valid: 2
Invalid: 2
```

### Q8. Calculate the total of valid records.

```python
records = ["100", "abc", "200", "300"]

total = 0

for record in records:

    try:
        total += int(record)

    except ValueError:
        print("Skipped:", record)

print("Total:", total)
```

Output:

```text
Skipped: abc
Total: 600
```

### Q9. Validate required fields.

```python
record = {
    "customer_id": 101,
    "name": "Rahul"
}

required = ["customer_id", "name", "email"]

missing = [
    field for field in required
    if field not in record
]

print("Missing:", missing)
```

Output:

```text
Missing: ['email']
```

### Q10. Log an exception.

```python
import logging

logging.basicConfig(level=logging.ERROR)

try:
    result = 10 / 0

except ZeroDivisionError:
    logging.exception("Calculation failed")
```

Output:

An ERROR log message with the exception traceback. The exact timestamp and formatting depend on the logging configuration.

## Data Engineering Questions

### Q11. Convert records and separate invalid records.

```python
records = [
    {"id": "101", "amount": "1000"},
    {"id": "102", "amount": "abc"},
    {"id": "103", "amount": "2000"}
]

valid = []
invalid = []

for record in records:

    try:
        valid.append({
            "id": int(record["id"]),
            "amount": float(record["amount"])
        })

    except (ValueError, KeyError) as error:
        invalid.append({
            "record": record,
            "error": str(error)
        })

print("Valid count:", len(valid))
print("Invalid count:", len(invalid))
```

Output:

```text
Valid count: 2
Invalid count: 1
```

### Q12. Create a custom data-quality exception.

```python
class DataQualityError(Exception):
    pass

def validate(record):

    if record.get("customer_id") is None:
        raise DataQualityError("Customer ID missing")

    return True

try:
    print(validate({"customer_id": 101}))

except DataQualityError as error:
    print(error)
```

Output:

```text
True
```

### Q13. Calculate sales total while skipping invalid records.

```python
records = [
    {"id": 101, "amount": "100"},
    {"id": 102, "amount": "abc"},
    {"id": 103, "amount": "200"},
    {"id": 104, "amount": "300"}
]

total = 0
valid_count = 0
invalid_count = 0

for record in records:

    try:
        total += int(record["amount"])
        valid_count += 1

    except (ValueError, KeyError):
        invalid_count += 1

print("Total:", total)
print("Valid:", valid_count)
print("Invalid:", invalid_count)
```

Output:

```text
Total: 600
Valid: 3
Invalid: 1
```

### Q14. Validate a pipeline configuration.

```python
class InvalidConfigurationError(Exception):
    pass

def validate_config(config):

    batch_size = config.get("batch_size")

    if not isinstance(batch_size, int) or batch_size <= 0:
        raise InvalidConfigurationError(
            "Batch size must be a positive integer"
        )

    return True

try:
    print(validate_config({"batch_size": 1000}))

except InvalidConfigurationError as error:
    print(error)
```

Output:

```text
True
```

## Interview Questions and Answers

1. **Why is exception handling important in Data Engineering?**  
   It allows applications to respond to file, API, database and data-processing failures.

2. **How do you handle missing files?**  
   Catch `FileNotFoundError` and report or log the missing source.

3. **How do you handle invalid CSV values?**  
   Catch conversion errors such as `ValueError` and separate invalid records.

4. **How do you handle invalid JSON?**  
   Catch `json.JSONDecodeError`.

5. **How do you handle missing fields?**  
   Use `dict.get()` for optional fields and explicit validation for mandatory fields.

6. **What is logging?**  
   Recording application events and errors for monitoring and troubleshooting.

7. **What is a quarantine dataset?**  
   A separate storage location for invalid records that need investigation or correction.

8. **What is record-level error handling?**  
   Handling an individual bad record while allowing other records to continue.

9. **What is pipeline-level error handling?**  
   Handling a failure that prevents a processing step or the pipeline from completing.

10. **What is retry logic?**  
    Reattempting an operation when a suitable temporary failure occurs.

11. **Should we retry invalid data?**  
    Usually not. Invalid data requires correction, not repeated execution.

12. **What should be logged?**  
    Pipeline name, source, timestamp, record ID where appropriate, error type, message and execution context.

## Revision Challenge – Mini ETL Error Handling

Create a program that:
- Accepts a list of sales records.
- Converts amount into a numeric value.
- Rejects missing IDs and invalid amounts.
- Separates valid and invalid records.
- Calculates the valid sales total.
- Displays record counts.

Input:

```python
records = [
    {"id": 101, "amount": "1000"},
    {"id": 102, "amount": "abc"},
    {"id": 103, "amount": "2000"},
    {"amount": "500"}
]
```

Expected output:

```text
Valid records: 2
Invalid records: 2
Total sales: 3000
```

Solution:

```python
records = [
    {"id": 101, "amount": "1000"},
    {"id": 102, "amount": "abc"},
    {"id": 103, "amount": "2000"},
    {"amount": "500"}
]

valid_records = []
invalid_records = []

total_sales = 0

for record in records:

    try:

        if record.get("id") is None:
            raise ValueError("Record ID is missing")

        amount = float(record["amount"])

        valid_record = {
            "id": record["id"],
            "amount": amount
        }

        valid_records.append(valid_record)
        total_sales += amount

    except (ValueError, KeyError) as error:

        invalid_records.append({
            "record": record,
            "error": str(error)
        })

print("Valid records:", len(valid_records))
print("Invalid records:", len(invalid_records))
print("Total sales:", int(total_sales))
```
