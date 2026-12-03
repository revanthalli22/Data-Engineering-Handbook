# ============================================================
# PYTHON EXCEPTION HANDLING - DATA ENGINEERING USE CASES
# ============================================================

import csv
import json
import logging
from pathlib import Path


# Example 01: Handle missing source file

try:
    with open("sales.csv", "r", encoding="utf-8") as file:
        content = file.read()

except FileNotFoundError:
    print("Sales source file not found")


# Example 02: Handle invalid integer values

values = ["100", "200", "abc", "300"]

for value in values:

    try:
        amount = int(value)
        print("Valid:", amount)

    except ValueError:
        print("Invalid amount:", value)


# Example 03: Handle missing dictionary fields

record = {
    "customer_id": 101,
    "name": "Rahul"
}

try:
    print(record["email"])

except KeyError:
    print("Email field missing")


# Example 04: Handle missing optional JSON fields

record = {
    "customer_id": 101,
    "name": "Rahul"
}

print(record.get("email", "Not Available"))


# Example 05: Handle invalid JSON

json_text = '{"id": 101,}'

try:
    data = json.loads(json_text)

except json.JSONDecodeError:
    print("Invalid JSON")


# Example 06: Validate required JSON fields

record = {
    "customer_id": 101,
    "name": "Rahul"
}

required_fields = ["customer_id", "name", "email"]

missing_fields = [
    field for field in required_fields
    if field not in record
]

if missing_fields:
    print("Missing fields:", missing_fields)


# Example 07: Process valid and invalid records

records = [
    {"id": 101, "amount": "100"},
    {"id": 102, "amount": "abc"},
    {"id": 103, "amount": "300"}
]

valid_records = []
invalid_records = []

for record in records:

    try:
        amount = int(record["amount"])

        valid_records.append({
            "id": record["id"],
            "amount": amount
        })

    except (ValueError, KeyError) as error:

        invalid_records.append({
            "record": record,
            "error": str(error)
        })

print("Valid:", valid_records)
print("Invalid:", invalid_records)


# Example 08: Write invalid records to a JSON file

with open("invalid_records.json", "w", encoding="utf-8") as file:
    json.dump(invalid_records, file, indent=4)

print("Invalid records saved")


# Example 09: Configure logging

logging.basicConfig(
    filename="pipeline_errors.log",
    level=logging.ERROR,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

try:
    result = 10 / 0

except ZeroDivisionError:
    logging.exception("Calculation failed")

print("Logging example completed")


# Example 10: Validate CSV records

records = [
    {"id": "101", "amount": "1000"},
    {"id": "102", "amount": "abc"},
    {"id": "103", "amount": "2000"}
]

valid_records = []

for record in records:

    try:

        clean_record = {
            "id": int(record["id"]),
            "amount": float(record["amount"])
        }

        valid_records.append(clean_record)

    except (ValueError, KeyError) as error:
        print("Invalid record:", record, error)

print("Valid records:", valid_records)


# Example 11: Save valid records to CSV

with open("valid_sales.csv", "w", newline="", encoding="utf-8") as file:

    fieldnames = ["id", "amount"]

    writer = csv.DictWriter(file, fieldnames=fieldnames)

    writer.writeheader()
    writer.writerows(valid_records)

print("Valid CSV created")


# Example 12: Custom ETL exception

class DataQualityError(Exception):
    pass


def validate_record(record):

    if record.get("customer_id") is None:
        raise DataQualityError("Customer ID is required")

    return True


try:
    validate_record({"name": "Rahul"})

except DataQualityError as error:
    print("Data quality failure:", error)


# Example 13: Retry structure for a transient failure

attempts = 3

for attempt in range(1, attempts + 1):

    try:
        print("Attempt:", attempt)

        # Simulate a successful operation
        operation_succeeded = True

        if operation_succeeded:
            print("Operation successful")
            break

    except ConnectionError:
        print("Connection failed")


# Example 14: Pipeline-level error handling

def run_pipeline():

    try:
        records = [100, 200, 300]

        total = sum(records)

        print("Total:", total)

    except TypeError as error:
        print("Pipeline failed:", error)
        raise

    else:
        print("Pipeline completed successfully")

    finally:
        print("Pipeline execution ended")


run_pipeline()


# Example 15: Record-level validation and aggregation

records = [
    {"id": 101, "amount": "100"},
    {"id": 102, "amount": "abc"},
    {"id": 103, "amount": "200"},
    {"id": 104, "amount": "300"}
]

total = 0
valid_count = 0
invalid_count = 0

for record in records:

    try:
        amount = int(record["amount"])
        total += amount
        valid_count += 1

    except (ValueError, KeyError):
        invalid_count += 1

print("Total:", total)
print("Valid records:", valid_count)
print("Invalid records:", invalid_count)


# Example 16: Safe file discovery

input_folder = Path("input")

try:

    if not input_folder.exists():
        raise FileNotFoundError("Input folder does not exist")

    files = list(input_folder.glob("*.csv"))

    print("CSV files found:", len(files))

except FileNotFoundError as error:
    print(error)
