# ============================================================
# *ARGS AND **KWARGS
# ============================================================

# Example 01: Basic *args

def display(*args):
    print(args)

display(10, 20, 30)


# Example 02: Add variable numbers of values

def add_numbers(*args):
    return sum(args)

print(add_numbers(10, 20, 30))


# Example 03: Iterate through args

def display_skills(*args):
    for skill in args:
        print(skill)

display_skills("Python", "SQL", "PySpark")


# Example 04: Normal parameter with args

def employee(name, *skills):
    print("Name:", name)
    print("Skills:", skills)

employee("Revanth", "Python", "SQL", "PySpark")


# Example 05: Basic kwargs

def employee_details(**kwargs):
    print(kwargs)

employee_details(name="Revanth", role="Data Engineer")


# Example 06: Access kwargs

def employee_details(**kwargs):
    print(kwargs["name"])
    print(kwargs["role"])

employee_details(name="Revanth", role="Data Engineer")


# Example 07: Iterate through kwargs

def display_details(**kwargs):
    for key, value in kwargs.items():
        print(key, value)

display_details(name="Rahul", city="Chennai")


# Example 08: args and kwargs together

def process(*args, **kwargs):
    print("Arguments:", args)
    print("Keyword arguments:", kwargs)

process(10, 20, name="Revanth", role="Engineer")


# Example 09: Calculate average using args

def calculate_average(*args):
    if not args:
        return 0

    return sum(args) / len(args)

print(calculate_average(10, 20, 30))


# Example 10: Maximum using args

def find_maximum(*args):
    return max(args)

print(find_maximum(10, 50, 30))


# Example 11: Pipeline configuration using kwargs

def pipeline_config(**kwargs):
    for key, value in kwargs.items():
        print(key, ":", value)

pipeline_config(
    source="PostgreSQL",
    target="Azure SQL",
    batch_size=1000,
    load_type="incremental"
)


# Example 12: Default value with kwargs

def configure_pipeline(**kwargs):
    batch_size = kwargs.get("batch_size", 1000)
    retry_count = kwargs.get("retry_count", 3)

    print("Batch size:", batch_size)
    print("Retry count:", retry_count)

configure_pipeline(batch_size=2000)


# Example 13: Unpack a list

def add(a, b, c):
    return a + b + c

numbers = [10, 20, 30]

print(add(*numbers))


# Example 14: Unpack a dictionary

def employee(name, role):
    print(name, role)

details = {
    "name": "Revanth",
    "role": "Data Engineer"
}

employee(**details)


# Example 15: Keyword-only argument

def create_job(name, *, environment):
    print(name, environment)

create_job("Sales_Load", environment="PROD")


# Example 16: Flexible logging function

def log_message(message, **metadata):
    print("Message:", message)

    for key, value in metadata.items():
        print(key, value)

log_message(
    "Pipeline completed",
    pipeline="Sales_Load",
    status="SUCCESS",
    records=1000
)
