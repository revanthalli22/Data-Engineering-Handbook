# ============================================================
# PYTHON FUNCTIONS - BASICS
# ============================================================

# Example 01: First function

def greet():
    print("Hello Python")

greet()


# Example 02: Calling a function multiple times

def welcome():
    print("Welcome to Data Engineering")

welcome()
welcome()
welcome()


# Example 03: Function with one parameter

def greet_user(name):
    print("Hello", name)

greet_user("Revanth")


# Example 04: Function with two parameters

def add_numbers(a, b):
    print(a + b)

add_numbers(10, 20)


# Example 05: Function with three parameters

def employee_details(name, role, experience):
    print("Name:", name)
    print("Role:", role)
    print("Experience:", experience)

employee_details("Revanth", "Data Engineer", 2)


# Example 06: Function with return

def multiply(a, b):
    return a * b

result = multiply(5, 4)
print("Multiplication:", result)


# Example 07: Function with condition

def check_even_odd(number):
    if number % 2 == 0:
        print("Even")
    else:
        print("Odd")

check_even_odd(10)
check_even_odd(7)


# Example 08: Function with loop

def print_numbers():
    for number in range(1, 6):
        print(number)

print_numbers()


# Example 09: Function returning a list

def get_numbers():
    return [10, 20, 30, 40]

numbers = get_numbers()
print(numbers)


# Example 10: Function calling another function

def get_amount():
    return 5000

def display_amount():
    amount = get_amount()
    print("Amount:", amount)

display_amount()


# Example 11: Calculate total sales

def calculate_sales(sales):
    total = 0

    for amount in sales:
        total += amount

    return total

sales = [1000, 2000, 3000]

print("Total Sales:", calculate_sales(sales))


# Example 12: Calculate average

def calculate_average(numbers):
    if len(numbers) == 0:
        return 0

    return sum(numbers) / len(numbers)

values = [10, 20, 30, 40]

print("Average:", calculate_average(values))


# Example 13: Find maximum value

def find_maximum(numbers):
    return max(numbers)

print("Maximum:", find_maximum([10, 50, 30]))


# Example 14: Count records

def count_records(records):
    return len(records)

employees = ["A", "B", "C", "D"]

print("Record Count:", count_records(employees))


# Example 15: Validate a record

def validate_age(age):
    if age >= 18:
        return "Valid"
    return "Invalid"

print(validate_age(25))
print(validate_age(15))


# Example 16: Convert name to uppercase

def format_name(name):
    return name.upper()

print(format_name("revanth"))


# Example 17: Calculate order total

def calculate_order_total(prices):
    total = 0

    for price in prices:
        total += price

    return total

order_prices = [250, 500, 750]

print("Order Total:", calculate_order_total(order_prices))


# Example 18: Process multiple records

def process_records(records):
    for record in records:
        print("Processing:", record)

data = ["R001", "R002", "R003"]

process_records(data)


# Example 19: Check missing values

def check_missing(value):
    if value is None:
        return "Missing"
    return "Available"

print(check_missing(None))
print(check_missing("Python"))


# Example 20: Main function pattern

def main():
    print("Starting Python program")
    greet()
    print("Program completed")

if __name__ == "__main__":
    main()
