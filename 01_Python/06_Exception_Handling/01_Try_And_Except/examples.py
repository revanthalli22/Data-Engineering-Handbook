# ============================================================
# PYTHON EXCEPTION HANDLING - TRY AND EXCEPT
# ============================================================


# Example 01: Basic exception handling

try:
    result = 10 / 0

except ZeroDivisionError:
    print("Cannot divide by zero")


# Example 02: Handle ValueError

try:
    number = int("abc")

except ValueError:
    print("Invalid number")


# Example 03: Handle TypeError

try:
    result = "100" + 50

except TypeError:
    print("Cannot combine string and integer")


# Example 04: Handle IndexError

numbers = [10, 20, 30]

try:
    print(numbers[5])

except IndexError:
    print("Invalid list index")


# Example 05: Handle KeyError

employee = {"id": 101, "name": "Rahul"}

try:
    print(employee["salary"])

except KeyError:
    print("Salary field not found")


# Example 06: Handle FileNotFoundError

try:
    with open("missing.txt", "r", encoding="utf-8") as file:
        print(file.read())

except FileNotFoundError:
    print("File does not exist")


# Example 07: Multiple except blocks

try:
    number = int("abc")
    result = 100 / number

except ValueError:
    print("Invalid integer")

except ZeroDivisionError:
    print("Cannot divide by zero")


# Example 08: One except for multiple exceptions

try:
    number = int("abc")

except (ValueError, TypeError):
    print("Invalid input")


# Example 09: Capture exception details

try:
    result = 10 / 0

except ZeroDivisionError as error:
    print("Error:", error)


# Example 10: Exception handling inside a function

def divide_numbers(a, b):

    try:
        return a / b

    except ZeroDivisionError:
        return "Cannot divide by zero"


print(divide_numbers(10, 2))
print(divide_numbers(10, 0))


# Example 11: Handle invalid data records

records = ["100", "200", "abc", "300"]

for record in records:

    try:
        amount = int(record)
        print(amount)

    except ValueError:
        print("Invalid amount:", record)


# Example 12: Handle multiple record errors

records = [
    {"id": 101, "amount": "1000"},
    {"id": 102, "amount": "abc"},
    {"id": 103, "amount": "2000"}
]

for record in records:

    try:
        amount = int(record["amount"])
        print("Amount:", amount)

    except (ValueError, KeyError) as error:
        print("Record error:", error)


# Example 13: Handle missing dictionary keys safely

employee = {"id": 101, "name": "Rahul"}

try:
    department = employee["department"]

except KeyError as error:
    print("Missing field:", error)


# Example 14: Validate numeric input

value = "500"

try:
    number = float(value)
    print("Valid number:", number)

except ValueError:
    print("Invalid numeric value")


# Example 15: Catch an exception and continue processing

values = [10, 0, 5, 0, 2]

for value in values:

    try:
        result = 100 / value
        print(result)

    except ZeroDivisionError:
        print("Skipped zero value")
