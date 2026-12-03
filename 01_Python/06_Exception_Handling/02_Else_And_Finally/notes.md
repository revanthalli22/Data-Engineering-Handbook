# Python Exception Handling – Else and Finally

## 1. Introduction

Python exception handling supports four important blocks:

- `try`
- `except`
- `else`
- `finally`

Each block has a different responsibility.

## 2. What Is else?

The `else` block executes only when the `try` block completes without raising an exception.

Syntax:

```python
try:
    # Risky code

except ValueError:
    # Error handling

else:
    # Runs when try succeeds
```

Example:

```python
try:
    number = int("100")

except ValueError:
    print("Invalid number")

else:
    print("Conversion successful")
```

Output:

```text
Conversion successful
```

If the conversion fails, the `else` block does not execute.

## 3. What Is finally?

The `finally` block executes when control leaves the `try` statement, whether an exception occurred or not.

Syntax:

```python
try:
    # Risky code

except ValueError:
    # Handle exception

finally:
    # Cleanup code
```

Example:

```python
try:
    result = 10 / 2

except ZeroDivisionError:
    print("Division error")

finally:
    print("Execution completed")
```

Output:

```text
Execution completed
```

The `try` succeeds, so the `except` block is skipped. The `finally` block still executes.

## 4. Using try, except, else and finally Together

```python
try:
    number = int("100")
    result = 100 / number

except ValueError:
    print("Invalid input")

except ZeroDivisionError:
    print("Cannot divide by zero")

else:
    print("Result:", result)

finally:
    print("Program completed")
```

Output:

```text
Result: 1.0
Program completed
```

## 5. Execution Flow

| Situation | try | except | else | finally |
|---|---|---|---|---|
| No exception | Executes | Skipped | Executes | Executes |
| Matching exception | Executes | Executes | Skipped | Executes |
| Unmatched exception | Executes | Skipped | Skipped | Executes before propagation |

## 6. Difference Between else and finally

| else | finally |
|---|---|
| Runs only when try succeeds | Runs when control exits the try statement |
| Used for success-only logic | Used for cleanup logic |
| Skipped when an exception occurs | Normally still executes when an exception occurs |

## 7. Example – File Processing

```python
file = None

try:
    file = open("sample.txt", "r", encoding="utf-8")
    content = file.read()

except FileNotFoundError:
    print("File not found")

else:
    print("File read successfully")

finally:
    if file is not None:
        file.close()

    print("File processing finished")
```

This demonstrates manual cleanup. For ordinary file handling, prefer `with open(...)` because it already manages file closure.

## 8. Example – Data Conversion

```python
try:
    amount = int("500")

except ValueError:
    print("Invalid amount")

else:
    print("Valid amount:", amount)

finally:
    print("Validation finished")
```

## 9. Important Notes

1. `else` must follow the `except` blocks, if present.
2. `finally` follows the `except` and optional `else` blocks.
3. `finally` is commonly used for cleanup.
4. `else` keeps success-only logic separate from error handling.
5. `finally` normally executes even when an exception propagates.
6. A process termination or forced shutdown can prevent normal cleanup from completing.

## 10. Data Engineering Example

A data pipeline may:
- Read source data in `try`.
- Handle read failures in `except`.
- Transform successfully read data in `else`.
- Record completion or perform cleanup in `finally`.

```python
try:
    records = [100, 200, 300]

except Exception as error:
    print("Pipeline failed:", error)

else:
    print("Records processed:", len(records))

finally:
    print("Pipeline execution ended")
```

## 11. Interview Questions and Answers

### Q1. What is else in exception handling?

The `else` block executes when the `try` block completes without raising an exception.

### Q2. What is finally?

A block used for cleanup that executes when control leaves the try statement, including when an exception propagates.

### Q3. Difference between else and finally?

`else` runs only on success; `finally` normally runs regardless of success or failure.

### Q4. Is except mandatory when using finally?

No. A `try` statement can use `finally` without an `except` block.

### Q5. Can we use else without except?

Yes. A `try` block can be followed by `else` and `finally`.

### Q6. Why use finally?

To perform cleanup, such as releasing resources.

### Q7. Does finally execute when an exception occurs?

Normally, yes, before the exception continues propagating.

### Q8. Can finally be used for file handling?

Yes, although the `with` statement is generally preferred for files.

### Q9. Does else execute when an exception occurs?

No. It executes only when the try block succeeds.

### Q10. How are these blocks useful in ETL pipelines?

They separate successful processing, error handling and cleanup responsibilities.

## Quick Revision

- `try` – Risky operation.
- `except` – Error handling.
- `else` – Success-only operations.
- `finally` – Cleanup operations.
