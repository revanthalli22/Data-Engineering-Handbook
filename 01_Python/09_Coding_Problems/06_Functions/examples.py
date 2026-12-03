# Functions – Python Coding Examples

# 01. Addition
def add(a, b):
    return a + b

print("01.", add(10, 20))

# 02. Even check
def is_even(n):
    return n % 2 == 0

print("\n02.", is_even(10))

# 03. Factorial
def factorial(n):
    if n < 0:
        raise ValueError("Negative factorial is undefined")
    result = 1
    for i in range(1, n + 1):
        result *= i
    return result

print("\n03.", factorial(5))

# 04. Prime check
def is_prime(n):
    if n < 2:
        return False
    for i in range(2, int(n ** 0.5) + 1):
        if n % i == 0:
            return False
    return True

print("\n04.", is_prime(17))

# 05. Palindrome check
def is_palindrome(text):
    return text == text[::-1]

print("\n05.", is_palindrome("madam"))

# 06. Find maximum
def find_max(values):
    if not values:
        raise ValueError("List cannot be empty")
    largest = values[0]
    for value in values:
        if value > largest:
            largest = value
    return largest

print("\n06.", find_max([10, 40, 20]))

# 07. Remove duplicates
def remove_duplicates(values):
    return list(dict.fromkeys(values))

print("\n07.", remove_duplicates([1, 2, 1, 3]))

# 08. Frequency count
def frequency_count(values):
    result = {}
    for value in values:
        result[value] = result.get(value, 0) + 1
    return result

print("\n08.", frequency_count(["A", "B", "A"]))

# 09. Calculate average
def average(values):
    if not values:
        raise ValueError("Values cannot be empty")
    return sum(values) / len(values)

print("\n09.", average([10, 20, 30]))

# 10. Default argument
def greet(name, message="Hello"):
    return f"{message}, {name}"

print("\n10.", greet("Ravi"))

# 11. Return multiple values
def calculate(a, b):
    return a + b, a * b

print("\n11.", calculate(5, 3))

# 12. *args
def total(*numbers):
    return sum(numbers)

print("\n12.", total(10, 20, 30))

# 13. **kwargs
def show_details(**details):
    return details

print("\n13.", show_details(name="Ravi", city="Chennai"))

# 14. Validate customer
def validate_customer(record):
    required = ["customer_id", "name"]
    return all(
        field in record and record[field] is not None
        for field in required
    )

print("\n14.", validate_customer({"customer_id": 101, "name": "Ravi"}))

# 15. Transform order
def transform_order(order):
    result = order.copy()
    result["total"] = result["quantity"] * result["price"]
    return result

print(
    "\n15.",
    transform_order({"order_id": 1, "quantity": 2, "price": 100})
)

# 16. Recursive factorial
def recursive_factorial(n):
    if n < 0:
        raise ValueError("Negative input")
    if n <= 1:
        return 1
    return n * recursive_factorial(n - 1)

print("\n16.", recursive_factorial(5))

# 17. Separate valid and invalid records
def separate_records(records):
    valid, invalid = [], []
    for record in records:
        if record.get("id") is not None:
            valid.append(record)
        else:
            invalid.append(record)
    return valid, invalid

print(
    "\n17.",
    separate_records([{"id": 1}, {"id": None}])
)

# 18. Calculate success rate
def success_rate(success, total):
    return 0 if total == 0 else success / total * 100

print("\n18.", success_rate(90, 100))

# 19. Keyword-only argument
def load_data(source, *, batch_size=1000):
    return {"source": source, "batch_size": batch_size}

print("\n19.", load_data("CUSTOMER_API", batch_size=500))

# 20. Function composition
def clean_name(name):
    return name.strip().title()

def create_customer(name):
    return {"customer_name": clean_name(name)}

print("\n20.", create_customer("  ravi kumar "))
