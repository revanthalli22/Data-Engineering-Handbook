# Else and Finally – Practice Questions and Solutions

## Beginner Questions

### Q1. Print a success message using else.

```python
try:
    number = int("100")

except ValueError:
    print("Invalid input")

else:
    print("Success")
```

Output:

```text
Success
```

### Q2. Print a message using finally.

```python
try:
    number = 10 / 2

finally:
    print("Completed")
```

Output:

```text
Completed
```

### Q3. Use except and finally together.

```python
try:
    number = 10 / 0

except ZeroDivisionError:
    print("Division error")

finally:
    print("Finished")
```

Output:

```text
Division error
Finished
```

### Q4. Use all four blocks.

```python
try:
    number = int("100")

except ValueError:
    print("Invalid")

else:
    print("Valid")

finally:
    print("Done")
```

Output:

```text
Valid
Done
```

### Q5. Check whether else executes after an exception.

```python
try:
    number = int("abc")

except ValueError:
    print("Error")

else:
    print("Success")

finally:
    print("Completed")
```

Output:

```text
Error
Completed
```

## Intermediate Questions

### Q6. Create a division function using all blocks.

```python
def divide(a, b):

    try:
        result = a / b

    except ZeroDivisionError:
        print("Cannot divide")

    else:
        print("Result:", result)

    finally:
        print("Function ended")


divide(10, 2)
```

Output:

```text
Result: 5.0
Function ended
```

### Q7. Validate numeric data.

```python
value = "500"

try:
    amount = int(value)

except ValueError:
    print("Invalid")

else:
    print("Valid:", amount)

finally:
    print("Validation ended")
```

Output:

```text
Valid: 500
Validation ended
```

### Q8. Handle a missing file and perform cleanup.

```python
file = None

try:
    file = open("missing.txt", "r", encoding="utf-8")

except FileNotFoundError:
    print("File missing")

finally:
    if file is not None:
        file.close()

    print("Cleanup completed")
```

Output:

```text
File missing
Cleanup completed
```

## Data Engineering Questions

### Q9. Process records using else.

```python
records = ["100", "200", "abc"]

for record in records:

    try:
        amount = int(record)

    except ValueError:
        print("Invalid:", record)

    else:
        print("Processed:", amount)
```

Output:

```text
Processed: 100
Processed: 200
Invalid: abc
```

### Q10. Calculate total using exception handling.

```python
values = ["100", "200", "abc", "300"]

total = 0

for value in values:

    try:
        amount = int(value)

    except ValueError:
        print("Skipped:", value)

    else:
        total += amount

    finally:
        pass

print("Total:", total)
```

Output:

```text
Skipped: abc
Total: 600
```

### Q11. Use finally to record pipeline completion.

```python
try:
    records = [100, 200, 300]
    print("Records:", len(records))

except Exception as error:
    print("Failed:", error)

finally:
    print("Pipeline step ended")
```

Output:

```text
Records: 3
Pipeline step ended
```

### Q12. Count successful and failed conversions.

```python
records = ["100", "abc", "200", "xyz"]

success = 0
failed = 0

for record in records:

    try:
        int(record)

    except ValueError:
        failed += 1

    else:
        success += 1

    finally:
        pass

print("Success:", success)
print("Failed:", failed)
```

Output:

```text
Success: 2
Failed: 2
```

## Interview Questions and Answers

1. **What is else?**  
   It executes only when the try block succeeds without an exception.

2. **What is finally?**  
   It is used for cleanup when control leaves the try statement.

3. **Difference between else and finally?**  
   `else` runs only on success; `finally` normally runs whether an exception occurs or not.

4. **Can we use finally without except?**  
   Yes.

5. **Can we use else without except?**  
   Yes, if it follows a try block and is followed by finally or the end of the statement.

6. **Does finally execute after an exception?**  
   Normally, yes.

7. **Can else handle exceptions?**  
   No. It contains success-only logic.

8. **What is a cleanup operation?**  
   Releasing resources such as files, connections and locks.

9. **Why is with preferred over manual finally for files?**  
   It manages file closure automatically and makes the code simpler.

10. **How does finally help ETL?**  
    It can perform cleanup and record the end of a processing step.

## Revision Challenge

Convert three values into integers:
- Print valid values.
- Handle invalid values.
- Print a final completion message.

Expected output:

```text
Valid: 100
Invalid: abc
Valid: 300
Processing completed
```

Solution:

```python
values = ["100", "abc", "300"]

try:
    for value in values:

        try:
            number = int(value)

        except ValueError:
            print("Invalid:", value)

        else:
            print("Valid:", number)

finally:
    print("Processing completed")
```
