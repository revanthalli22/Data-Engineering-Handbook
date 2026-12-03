# ============================================================
# VARIABLE SCOPE AND LIFETIME
# ============================================================

# Example 01: Local variable

def local_example():
    message = "Hello"
    print(message)

local_example()


# Example 02: Global variable

company = "GainInsights"

def display_company():
    print(company)

display_company()


# Example 03: Global and local variables with same name

value = 100

def display_value():
    value = 200
    print("Local:", value)

display_value()
print("Global:", value)


# Example 04: Using global keyword

count = 0

def update_count():
    global count
    count += 1

update_count()
print(count)


# Example 05: Enclosing scope

def outer():
    message = "Data Engineering"

    def inner():
        print(message)

    inner()

outer()


# Example 06: Using nonlocal

def outer_function():
    count = 0

    def inner_function():
        nonlocal count
        count += 1

    inner_function()
    print(count)

outer_function()


# Example 07: Multiple local variables

def employee():
    name = "Rahul"
    role = "Data Engineer"

    print(name, role)

employee()


# Example 08: Built-in scope

def calculate_total(numbers):
    return sum(numbers)

print(calculate_total([10, 20, 30]))


# Example 09: Function parameters are local names

def greet(name):
    print(name)

greet("Revanth")


# Example 10: Nested scope

def outer():
    department = "IT"

    def middle():
        role = "Engineer"

        def inner():
            print(department, role)

        inner()

    middle()

outer()


# Example 11: Return a value from a local variable

def get_message():
    message = "Success"
    return message

result = get_message()
print(result)


# Example 12: Independent function calls

def counter():
    count = 0
    count += 1
    print(count)

counter()
counter()
counter()


# Example 13: Avoid global state by passing arguments

def process_data(records, source):
    print("Source:", source)
    print("Record count:", len(records))

data = [101, 102, 103]

process_data(data, "PostgreSQL")


# Example 14: LEGB demonstration

name = "Global"

def outer():
    name = "Enclosing"

    def inner():
        name = "Local"
        print(name)

    inner()

outer()
print(name)
