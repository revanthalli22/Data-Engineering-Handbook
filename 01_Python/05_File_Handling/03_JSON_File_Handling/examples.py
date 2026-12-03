# ============================================================
# PYTHON FILE HANDLING - JSON
# ============================================================

import json


# Example 01: Create a Python dictionary

employee = {
    "id": 101,
    "name": "Rahul",
    "department": "IT"
}

print(employee)


# Example 02: Write JSON into a file

with open("employee.json", "w", encoding="utf-8") as file:
    json.dump(employee, file, indent=4)


# Example 03: Read JSON from a file

with open("employee.json", "r", encoding="utf-8") as file:
    data = json.load(file)

print(data)


# Example 04: Access JSON values

print(data["name"])
print(data["department"])


# Example 05: Convert JSON string into dictionary

json_string = '{"id": 101, "name": "Revanth"}'

data = json.loads(json_string)

print(data)
print(data["name"])


# Example 06: Convert dictionary into JSON string

employee = {
    "id": 102,
    "name": "Anu"
}

json_string = json.dumps(employee)

print(json_string)


# Example 07: Pretty-print JSON

json_string = json.dumps(employee, indent=4)

print(json_string)


# Example 08: Sort JSON keys

json_string = json.dumps(employee, indent=4, sort_keys=True)

print(json_string)


# Example 09: Nested JSON

order = {
    "order_id": 501,
    "customer": {
        "name": "Rahul",
        "city": "Chennai"
    }
}

print(order["customer"]["city"])


# Example 10: JSON containing a list

orders = {
    "data": [
        {"id": 1, "amount": 1000},
        {"id": 2, "amount": 2000}
    ]
}

for record in orders["data"]:
    print(record["amount"])


# Example 11: Calculate total from nested JSON

total = 0

for record in orders["data"]:
    total += record["amount"]

print("Total:", total)


# Example 12: Handle missing fields

customer = {
    "id": 101,
    "name": "Rahul"
}

print(customer.get("city", "Not Available"))


# Example 13: Handle invalid JSON

invalid_json = '{"id": 101,}'

try:
    data = json.loads(invalid_json)
except json.JSONDecodeError:
    print("Invalid JSON")


# Example 14: Create pipeline configuration

config = {
    "pipeline": "Sales_Load",
    "source": "PostgreSQL",
    "target": "Azure SQL",
    "batch_size": 1000,
    "load_type": "incremental"
}

with open("pipeline_config.json", "w", encoding="utf-8") as file:
    json.dump(config, file, indent=4)


# Example 15: Read pipeline configuration

with open("pipeline_config.json", "r", encoding="utf-8") as file:
    config = json.load(file)

print(config["pipeline"])
print(config["batch_size"])


# Example 16: Transform API-style JSON records

api_response = {
    "status": "success",
    "data": [
        {"id": 101, "name": "rahul"},
        {"id": 102, "name": "revanth"}
    ]
}

transformed_records = []

for record in api_response["data"]:
    transformed_records.append({
        "id": record["id"],
        "name": record["name"].upper()
    })

print(transformed_records)


# Example 17: Filter JSON records

valid_records = []

for record in api_response["data"]:
    if record.get("id") is not None:
        valid_records.append(record)

print(valid_records)


# Example 18: Extract specific fields

for record in api_response["data"]:
    print({
        "employee_id": record["id"],
        "employee_name": record["name"]
    })


# Example 19: Calculate order total

order = {
    "items": [
        {"product": "Laptop", "amount": 50000},
        {"product": "Mouse", "amount": 1000}
    ]
}

total = sum(item["amount"] for item in order["items"])

print("Order total:", total)


# Example 20: Validate required fields

record = {
    "id": 101,
    "name": "Rahul"
}

required_fields = ["id", "name", "department"]

missing_fields = [
    field for field in required_fields
    if field not in record
]

print("Missing fields:", missing_fields)
