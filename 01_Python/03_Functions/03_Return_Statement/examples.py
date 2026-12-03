# ============================================================
# PYTHON RETURN STATEMENT
# ============================================================

# Example 01: Basic return

def add(a, b):
    return a + b

print(add(10, 20))


# Example 02: Print without return

def multiply(a, b):
    print(a * b)

result = multiply(5, 4)
print("Returned value:", result)


# Example 03: Function returning None

def greet():
    print("Hello")

result = greet()
print(result)


# Example 04: Return an integer

def get_count():
    return 100

print(get_count())


# Example 05: Return a string

def get_status():
    return "SUCCESS"

print(get_status())


# Example 06: Return a Boolean

def is_valid(amount):
    return amount > 0

print(is_valid(500))


# Example 07: Return a list

def get_sales():
    return [1000, 2000, 3000]

sales = get_sales()
print(sales)


# Example 08: Return a dictionary

def get_employee():
    return {"id": 101, "name": "Rahul"}

employee = get_employee()
print(employee)


# Example 09: Return multiple values

def calculate(a, b):
    return a + b, a - b

addition, subtraction = calculate(20, 10)

print(addition)
print(subtraction)


# Example 10: Early return

def validate_age(age):
    if age < 18:
        return "Invalid"

    return "Valid"

print(validate_age(15))


# Example 11: Multiple conditions

def check_number(number):
    if number > 0:
        return "Positive"
    elif number < 0:
        return "Negative"
    return "Zero"

print(check_number(0))


# Example 12: Return total sales

def calculate_total(sales):
    total = 0

    for amount in sales:
        total += amount

    return total

print(calculate_total([1000, 2000, 3000]))


# Example 13: Return average

def calculate_average(numbers):
    if len(numbers) == 0:
        return None

    return sum(numbers) / len(numbers)

print(calculate_average([10, 20, 30]))
print(calculate_average([]))


# Example 14: Return filtered records

def successful_records(records):
    result = []

    for record in records:
        if record["status"] == "SUCCESS":
            result.append(record)

    return result

data = [
    {"id": 1, "status": "SUCCESS"},
    {"id": 2, "status": "FAILED"}
]

print(successful_records(data))


# Example 15: Return validation errors

def validate_record(record):
    errors = []

    if not record.get("id"):
        errors.append("Missing ID")

    if not record.get("name"):
        errors.append("Missing Name")

    return errors

print(validate_record({"id": 101}))


# Example 16: Return summary dictionary

def create_summary(records):
    return {
        "record_count": len(records),
        "total_amount": sum(records)
    }

print(create_summary([100, 200, 300]))


# Example 17: Return a calculated value to another function

def calculate_tax(amount):
    return amount * 0.18

def final_amount(amount):
    tax = calculate_tax(amount)
    return amount + tax

print(final_amount(1000))


# Example 18: Return first matching record

def find_customer(customers, customer_id):
    for customer in customers:
        if customer["id"] == customer_id:
            return customer

    return None

customers = [
    {"id": 1, "name": "A"},
    {"id": 2, "name": "B"}
]

print(find_customer(customers, 2))
