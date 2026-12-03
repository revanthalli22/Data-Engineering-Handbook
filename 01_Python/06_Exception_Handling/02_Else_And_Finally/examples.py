# ============================================================
# PYTHON EXCEPTION HANDLING - ELSE AND FINALLY
# ============================================================


# Example 01: Basic else

try:
    number = int("100")

except ValueError:
    print("Invalid number")

else:
    print("Conversion successful")


# Example 02: Else does not run on error

try:
    number = int("abc")

except ValueError:
    print("Invalid number")

else:
    print("Conversion successful")


# Example 03: Basic finally

try:
    result = 10 / 2

except ZeroDivisionError:
    print("Division error")

finally:
    print("Execution completed")


# Example 04: Finally executes after an exception

try:
    result = 10 / 0

except ZeroDivisionError:
    print("Cannot divide by zero")

finally:
    print("Cleanup completed")


# Example 05: Use all four blocks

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


# Example 06: Conversion with else

try:
    amount = int("500")

except ValueError:
    print("Invalid amount")

else:
    print("Amount:", amount)

finally:
    print("Validation finished")


# Example 07: File processing with finally

file = None

try:
    file = open("sample.txt", "r", encoding="utf-8")
    content = file.read()

except FileNotFoundError:
    print("File not found")

else:
    print(content)

finally:
    if file is not None:
        file.close()

    print("File operation completed")


# Example 08: Function with else and finally

def divide(a, b):

    try:
        result = a / b

    except ZeroDivisionError:
        print("Cannot divide by zero")

    else:
        print("Result:", result)

    finally:
        print("Function completed")


divide(10, 2)
divide(10, 0)


# Example 09: Data validation

value = "2500"

try:
    amount = float(value)

except ValueError:
    print("Invalid amount")

else:
    print("Valid amount:", amount)

finally:
    print("Validation process ended")


# Example 10: Process records

records = ["100", "200", "abc", "300"]

for record in records:

    try:
        amount = int(record)

    except ValueError:
        print("Invalid:", record)

    else:
        print("Processed:", amount)

    finally:
        print("Record attempt completed")


# Example 11: Multiple operations

try:
    numbers = [10, 20, 30]
    result = numbers[1]

except IndexError:
    print("Index error")

else:
    print("Value:", result)

finally:
    print("Processing finished")


# Example 12: ETL-style processing

try:
    records = [100, 200, 300]
    total = sum(records)

except TypeError:
    print("Invalid record data")

else:
    print("Total:", total)

finally:
    print("ETL step completed")
