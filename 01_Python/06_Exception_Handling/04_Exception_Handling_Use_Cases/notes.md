# Python Exception Handling – Practical Use Cases

## 1. Why Exception Handling Matters in Data Engineering

Data Engineering applications work with:
- Source files.
- CSV and JSON records.
- REST APIs.
- Databases.
- Pipeline configurations.
- Large batches of data.

Failures can occur at any stage.

Examples:
- Source file is missing.
- CSV contains invalid values.
- JSON is malformed.
- Required columns are missing.
- API request fails.
- Database connection fails.
- Data conversion fails.

Exception handling helps detect, report and manage these failures.

## 2. Handling Missing Files

Use `FileNotFoundError` when a requested file does not exist.

```python
try:
    with open("sales.csv", "r", encoding="utf-8") as file:
        data = file.read()

except FileNotFoundError:
    print("Sales source file not found")
```

## 3. Handling File Permission Errors

Use `PermissionError` when the process does not have the required permission.

```python
try:
    with open("restricted.txt", "r", encoding="utf-8") as file:
        print(file.read())

except PermissionError:
    print("Permission denied")
```

The actual error depends on the operating system and file permissions.

## 4. Handling CSV Data Errors

CSV values are usually read as strings. Convert them carefully.

```python
records = ["100", "200", "abc"]

for record in records:

    try:
        amount = int(record)

    except ValueError:
        print("Invalid amount:", record)
```

This prevents one invalid value from terminating the entire loop.

## 5. Handling Missing CSV Columns

```python
record = {
    "customer_id": 101,
    "name": "Rahul"
}

try:
    email = record["email"]

except KeyError:
    print("Email column is missing")
```

You can also validate required columns before processing the dataset.

## 6. Handling JSON Errors

Use `json.JSONDecodeError` when JSON text is invalid.

```python
import json

json_text = '{"id": 101,}'

try:
    data = json.loads(json_text)

except json.JSONDecodeError as error:
    print("Invalid JSON:", error)
```

## 7. Handling Missing JSON Fields

Use `dict.get()` when a field is optional.

```python
record = {
    "customer_id": 101,
    "name": "Rahul"
}

email = record.get("email")

print(email)
```

Output:

```text
None
```

For mandatory fields, validate explicitly and raise an exception if they are missing.

## 8. Logging Errors

Python provides a built-in `logging` module.

```python
import logging

logging.basicConfig(level=logging.ERROR)

try:
    result = 10 / 0

except ZeroDivisionError:
    logging.exception("Calculation failed")
```

`logging.exception()` includes exception information and is intended to be called inside an exception handler.

Common log levels:

| Level | Purpose |
|---|---|
| DEBUG | Detailed diagnostic information |
| INFO | Normal application events |
| WARNING | Unexpected situation that does not stop execution |
| ERROR | Operation failed |
| CRITICAL | Serious failure |

## 9. Handling API-Related Errors

When using an HTTP client such as `requests`, errors can include:
- Connection failures.
- Timeouts.
- HTTP error responses.
- Invalid response content.

Example:

```python
import requests

try:
    response = requests.get(
        "https://example.com/api",
        timeout=10
    )

    response.raise_for_status()

except requests.exceptions.Timeout:
    print("API request timed out")

except requests.exceptions.ConnectionError:
    print("Unable to connect to API")

except requests.exceptions.HTTPError as error:
    print("HTTP error:", error)
```

Note: `requests` is an external library. Install it separately using:

```powershell
python -m pip install requests
```

## 10. Handling Database-Related Errors

Database errors depend on the database library being used.

For example, database drivers commonly expose their own exception classes.

General pattern:

```python
try:
    # Execute database operation
    pass

except Exception as error:
    print("Database operation failed:", error)
    raise
```

In production, prefer the database driver's specific exceptions rather than catching all exceptions indiscriminately.

## 11. Record-Level vs Pipeline-Level Errors

### Record-level error

One record fails, but other records can continue.

Example:
- One sales amount contains invalid text.
- Other sales records are valid.

### Pipeline-level error

The entire processing step cannot continue.

Example:
- Required source file is missing.
- Database connection is unavailable.
- Required configuration is invalid.

This distinction is important when designing ETL error-handling strategies.

## 12. Valid and Invalid Record Separation

A common ETL approach is to separate valid and invalid records.

```python
records = [
    {"id": 101, "amount": "100"},
    {"id": 102, "amount": "abc"},
    {"id": 103, "amount": "300"}
]

valid_records = []
invalid_records = []

for record in records:

    try:
        amount = int(record["amount"])

        valid_records.append({
            "id": record["id"],
            "amount": amount
        })

    except (ValueError, KeyError) as error:
        invalid_records.append({
            "record": record,
            "error": str(error)
        })
```

This pattern is useful for creating error reports or quarantine datasets.

## 13. Retry Logic

Some failures are temporary, such as network timeouts.

A retry strategy can attempt an operation again.

Example:

```python
attempts = 3

for attempt in range(attempts):

    try:
        print("Performing operation")
        break

    except ConnectionError:
        print("Connection failed")
```

This example demonstrates the structure only. A real retry strategy should:
- Retry only appropriate transient errors.
- Use a delay between attempts.
- Apply a maximum attempt limit.
- Avoid retrying non-idempotent operations blindly.

## 14. Data Engineering Error-Handling Flow

```text
Start
  |
Read source data
  |
  v
Validate input
  |
  v
Valid record? ---- No ----> Capture error
  |                            |
 Yes                            v
  |                       Error report
  v
Transform data
  |
  v
Load target
  |
  v
Log status
  |
  v
End
```

## 15. Best Practices for ETL Error Handling

1. Validate input data before transformation.
2. Catch specific exceptions.
3. Separate record-level and pipeline-level failures.
4. Capture source file, record ID and error message.
5. Log exceptions with useful context.
6. Avoid silently discarding invalid records.
7. Use retry logic for appropriate transient failures.
8. Avoid retrying permanent data-quality failures.
9. Keep credentials and sensitive information out of logs.
10. Ensure resources are closed or released properly.

## 16. Interview Questions and Answers

### Q1. Why is exception handling important in Data Engineering?

It helps manage file, API, database and data-processing failures reliably.

### Q2. How do you handle a missing file?

Catch `FileNotFoundError` and log or report the missing source.

### Q3. How do you handle invalid CSV values?

Catch conversion exceptions such as `ValueError`, capture the invalid record and continue when the processing rules allow it.

### Q4. How do you handle invalid JSON?

Catch `json.JSONDecodeError`.

### Q5. How do you handle missing dictionary keys?

Use `dict.get()` for optional fields or validate required fields and raise a suitable exception.

### Q6. What is logging?

Logging records application events, errors and diagnostic information.

### Q7. What is the difference between record-level and pipeline-level errors?

A record-level error affects an individual record; a pipeline-level error prevents an entire processing step or pipeline from completing.

### Q8. What is a quarantine dataset?

A separate location where invalid or rejected records are stored for investigation or reprocessing.

### Q9. What is retry logic?

A strategy that attempts an operation again when a suitable temporary failure occurs.

### Q10. Should all exceptions be retried?

No. Retry transient errors only. Permanent errors, such as invalid data or missing required fields, generally need correction.

### Q11. What information should be logged?

Timestamp, pipeline or process name, source, record identifier where appropriate, error type, error message and execution context.

### Q12. How do you improve ETL reliability?

Use validation, structured logging, specific exception handling, retry strategies, monitoring and clear failure reporting.

## Quick Revision

- `FileNotFoundError` – Missing file.
- `PermissionError` – Permission failure.
- `JSONDecodeError` – Invalid JSON.
- `ValueError` – Invalid conversion value.
- `KeyError` – Missing dictionary key.
- `logging.exception()` – Log exception details.
- Record-level error – Individual record failure.
- Pipeline-level error – Processing step or pipeline failure.
- Retry – Repeat an operation for suitable transient errors.
