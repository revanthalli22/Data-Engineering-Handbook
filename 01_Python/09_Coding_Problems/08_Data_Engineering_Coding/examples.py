# Data Engineering Coding – Python Examples

# 01. Validate required customer fields
def validate_customer(record):
    required = ["customer_id", "name"]

    return all(
        field in record and record[field] is not None
        for field in required
    )

customer = {"customer_id": 101, "name": "Ravi"}
print("01.", validate_customer(customer))


# 02. Separate valid and invalid records
records = [
    {"id": 1, "name": "Ravi"},
    {"id": 2, "name": None},
    {"id": None, "name": "Priya"}
]

valid = []
invalid = []

for record in records:
    if record.get("id") is not None and record.get("name") is not None:
        valid.append(record)
    else:
        invalid.append(record)

print("\n02. Valid:", valid)
print("Invalid:", invalid)


# 03. Find duplicate business keys
ids = [101, 102, 101, 103, 102]
seen = set()
duplicates = []

for value in ids:
    if value in seen:
        duplicates.append(value)
    else:
        seen.add(value)

print("\n03.", duplicates)


# 04. Count records by status
statuses = ["SUCCESS", "FAILED", "SUCCESS", "SUCCESS"]
from collections import Counter

print("\n04.", dict(Counter(statuses)))


# 05. Calculate total sales by customer
sales = [
    {"customer_id": 101, "amount": 1000},
    {"customer_id": 102, "amount": 2000},
    {"customer_id": 101, "amount": 500}
]

totals = {}

for row in sales:
    customer_id = row["customer_id"]
    totals[customer_id] = totals.get(customer_id, 0) + row["amount"]

print("\n05.", totals)


# 06. Flatten nested JSON
record = {
    "customer": {"id": 101, "name": "Ravi"},
    "order": {"id": 5001, "amount": 1000}
}

flat_record = {
    "customer_id": record["customer"]["id"],
    "customer_name": record["customer"]["name"],
    "order_id": record["order"]["id"],
    "amount": record["order"]["amount"]
}

print("\n06.", flat_record)


# 07. Transform API records
api_records = [
    {"id": 1, "name": " ravi "},
    {"id": 2, "name": " priya "}
]

transformed = [
    {
        "customer_id": row["id"],
        "customer_name": row["name"].strip().upper()
    }
    for row in api_records
]

print("\n07.", transformed)


# 08. Process data in batches
def process_batches(records, batch_size):
    for start in range(0, len(records), batch_size):
        yield records[start:start + batch_size]

records = list(range(1, 11))

print("\n08.")
for batch in process_batches(records, 3):
    print(batch)


# 09. Identify incremental records
records = [
    {"id": 1, "updated_at": "2026-12-01"},
    {"id": 2, "updated_at": "2026-12-03"},
    {"id": 3, "updated_at": "2026-12-05"}
]

last_load_date = "2026-12-02"

incremental = [
    row for row in records
    if row["updated_at"] > last_load_date
]

print("\n09.", incremental)


# 10. Validate required columns
actual_columns = ["customer_id", "name", "city"]
required_columns = ["customer_id", "name"]

missing_columns = [
    column for column in required_columns
    if column not in actual_columns
]

print("\n10.", missing_columns)


# 11. Compare source and target counts
source_count = 1000
target_count = 1000

print("\n11.", "MATCH" if source_count == target_count else "MISMATCH")


# 12. Identify missing values
record = {"id": 101, "name": "Ravi", "city": None}

null_fields = [
    key for key, value in record.items()
    if value is None
]

print("\n12.", null_fields)


# 13. Create a pipeline summary
pipeline_runs = [
    {"pipeline": "Sales", "status": "SUCCESS", "records": 1000},
    {"pipeline": "Sales", "status": "FAILED", "records": 200},
    {"pipeline": "Inventory", "status": "SUCCESS", "records": 500}
]

summary = {}

for run in pipeline_runs:
    name = run["pipeline"]

    if name not in summary:
        summary[name] = {
            "total_records": 0,
            "success_runs": 0,
            "failed_runs": 0
        }

    summary[name]["total_records"] += run["records"]

    if run["status"] == "SUCCESS":
        summary[name]["success_runs"] += 1
    else:
        summary[name]["failed_runs"] += 1

print("\n13.", summary)


# 14. Apply a business rule
orders = [
    {"id": 1, "amount": 500},
    {"id": 2, "amount": 1500},
    {"id": 3, "amount": -100}
]

valid_orders = [
    row for row in orders
    if row["amount"] >= 0
]

invalid_orders = [
    row for row in orders
    if row["amount"] < 0
]

print("\n14. Valid:", valid_orders)
print("Invalid:", invalid_orders)


# 15. Generate load metadata
from datetime import datetime

def add_metadata(record):
    result = record.copy()
    result["load_timestamp"] = "2026-12-03 18:00:00"
    return result

print("\n15.", add_metadata({"id": 101}))


# 16. Deduplicate records by ID, keeping the first record
records = [
    {"id": 1, "name": "Ravi"},
    {"id": 1, "name": "Ravi Updated"},
    {"id": 2, "name": "Priya"}
]

seen = set()
unique_records = []

for record in records:
    if record["id"] not in seen:
        unique_records.append(record)
        seen.add(record["id"])

print("\n16.", unique_records)


# 17. Validate numeric amount
def validate_amount(value):
    return (
        isinstance(value, (int, float))
        and not isinstance(value, bool)
        and value >= 0
    )

print("\n17.", validate_amount(1000))
print("Invalid:", validate_amount(-50))


# 18. Extract nested order items
response = {
    "order_id": 5001,
    "items": [
        {"product": "Laptop", "quantity": 1},
        {"product": "Mouse", "quantity": 2}
    ]
}

for item in response["items"]:
    print("\n18.", response["order_id"], item["product"], item["quantity"])


# 19. Calculate batch record totals
batches = [[1, 2, 3], [4, 5], [6, 7, 8]]

batch_totals = [len(batch) for batch in batches]

print("\n19.", batch_totals)
print("Total:", sum(batch_totals))


# 20. Simple ETL function
def run_etl(source_records):
    valid_records = []

    for record in source_records:
        if record.get("id") is not None:
            transformed = record.copy()
            transformed["name"] = transformed["name"].strip().upper()
            valid_records.append(transformed)

    return valid_records

source = [
    {"id": 1, "name": " ravi "},
    {"id": 2, "name": " priya "}
]

print("\n20.", run_etl(source))
