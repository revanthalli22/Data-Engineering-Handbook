# ============================================================
# PYTHON RECURSION
# ============================================================

# Example 01: Basic recursion

def countdown(number):
    if number == 0:
        print("Done")
        return

    print(number)
    countdown(number - 1)

countdown(3)


# Example 02: Factorial

def factorial(number):
    if number == 0 or number == 1:
        return 1

    return number * factorial(number - 1)

print(factorial(5))


# Example 03: Factorial with validation

def safe_factorial(number):
    if number < 0:
        raise ValueError("Negative values are not supported")

    if number == 0 or number == 1:
        return 1

    return number * safe_factorial(number - 1)

print(safe_factorial(5))


# Example 04: Sum of numbers

def calculate_sum(number):
    if number == 0:
        return 0

    return number + calculate_sum(number - 1)

print(calculate_sum(5))


# Example 05: Fibonacci

def fibonacci(number):
    if number <= 1:
        return number

    return fibonacci(number - 1) + fibonacci(number - 2)

print(fibonacci(6))


# Example 06: Power calculation

def power(base, exponent):
    if exponent == 0:
        return 1

    return base * power(base, exponent - 1)

print(power(2, 4))


# Example 07: Sum of list

def sum_list(numbers):
    if not numbers:
        return 0

    return numbers[0] + sum_list(numbers[1:])

print(sum_list([10, 20, 30]))


# Example 08: Count list elements

def count_items(items):
    if not items:
        return 0

    return 1 + count_items(items[1:])

print(count_items([10, 20, 30, 40]))


# Example 09: Reverse a string

def reverse_string(text):
    if text == "":
        return ""

    return reverse_string(text[1:]) + text[0]

print(reverse_string("python"))


# Example 10: Find maximum in a list

def find_maximum(numbers):
    if len(numbers) == 1:
        return numbers[0]

    maximum_rest = find_maximum(numbers[1:])

    return numbers[0] if numbers[0] > maximum_rest else maximum_rest

print(find_maximum([10, 50, 20, 40]))


# Example 11: Traverse nested dictionary

def display_nested(data):
    if isinstance(data, dict):
        for key, value in data.items():
            print(key)
            display_nested(value)

data = {
    "customer": {
        "address": {
            "city": "Chennai"
        }
    }
}

display_nested(data)


# Example 12: Flatten nested list

def flatten(data):
    result = []

    for item in data:
        if isinstance(item, list):
            result.extend(flatten(item))
        else:
            result.append(item)

    return result

nested = [1, [2, 3], [4, [5, 6]]]

print(flatten(nested))


# Example 13: Recursive search

def find_value(data, target):
    if not isinstance(data, list):
        return data == target

    for item in data:
        if find_value(item, target):
            return True

    return False

values = [1, [2, 3], [4, [5, 6]]]

print(find_value(values, 5))
print(find_value(values, 10))
