# Custom Modules – Python Examples

# Example project:
#
# custom_module_demo/
#     main.py
#     data_utils.py
#
# For this single-file practice script, functions are defined
# directly here to demonstrate the same module concepts.


# 01. Create a reusable function
def add_numbers(a, b):
    return a + b


print("01. Addition:", add_numbers(10, 20))


# 02. Reusable record count
def count_records(records):
    return len(records)


customers = [
    {"id": 101, "name": "Ravi"},
    {"id": 102, "name": "Priya"}
]

print("\n02. Record count:", count_records(customers))


# 03. Validate a customer record
def validate_customer(record):
    required_fields = ["customer_id", "name"]

    for field in required_fields:
        if field not in record or record[field] is None:
            return False

    return True


customer = {"customer_id": 101, "name": "Ravi"}

print("\n03. Valid customer:", validate_customer(customer))


# 04. Validate an incomplete record
invalid_customer = {"customer_id": 102}

print("\n04. Invalid customer:", validate_customer(invalid_customer))


# 05. Calculate batch total
def calculate_batch_total(batch_counts):
    return sum(batch_counts)


print("\n05. Batch total:", calculate_batch_total([100, 200, 300]))


# 06. Format customer name
def format_name(name):
    return name.strip().title()


print("\n06. Formatted name:", format_name("  ravi kumar  "))


# 07. Filter successful records
def filter_successful_records(records):
    return [
        record
        for record in records
        if record["status"] == "SUCCESS"
    ]


pipeline_records = [
    {"id": 1, "status": "SUCCESS"},
    {"id": 2, "status": "FAILED"},
    {"id": 3, "status": "SUCCESS"}
]

print(
    "\n07. Successful records:",
    filter_successful_records(pipeline_records)
)


# 08. Module-style configuration constants
SOURCE_NAME = "CUSTOMER_API"
BATCH_SIZE = 1000

print("\n08. Source:", SOURCE_NAME)
print("Batch size:", BATCH_SIZE)


# 09. Reusable timestamp formatting
from datetime import datetime


def get_timestamp():
    return datetime(2026, 12, 3, 14, 30).strftime(
        "%Y-%m-%d %H:%M:%S"
    )


print("\n09. Timestamp:", get_timestamp())


# 10. Calculate a percentage
def calculate_percentage(success, total):
    if total == 0:
        return 0

    return (success / total) * 100


print("\n10. Success percentage:", calculate_percentage(90, 100))


# 11. Reusable column validation
def validate_columns(actual_columns, required_columns):
    return all(
        column in actual_columns
        for column in required_columns
    )


actual = ["customer_id", "name", "city"]
required = ["customer_id", "name"]

print("\n11. Required columns exist:", validate_columns(actual, required))


# 12. Build a reusable transformation
def transform_customer(record):
    return {
        "customer_id": record["customer_id"],
        "customer_name": record["name"].strip().upper()
    }


source_record = {
    "customer_id": 101,
    "name": " Ravi "
}

print("\n12. Transformed record:", transform_customer(source_record))


# 13. Reusable grouping function
def group_by_status(records):
    grouped = {}

    for record in records:
        status = record["status"]

        if status not in grouped:
            grouped[status] = []

        grouped[status].append(record)

    return grouped


print("\n13. Grouped records:", group_by_status(pipeline_records))


# 14. Reusable duplicate detection
def find_duplicates(values):
    seen = set()
    duplicates = set()

    for value in values:
        if value in seen:
            duplicates.add(value)
        else:
            seen.add(value)

    return sorted(duplicates)


customer_ids = [101, 102, 103, 102, 104, 101]

print("\n14. Duplicate IDs:", find_duplicates(customer_ids))


# 15. Main function pattern
def main():
    print("\n15. Main function executed")


if __name__ == "__main__":
    main()


# 16. Reusable safe division
def safe_divide(numerator, denominator):
    if denominator == 0:
        raise ValueError("Denominator cannot be zero")

    return numerator / denominator


print("\n16. Division:", safe_divide(100, 4))


# 17. Reusable file extension extraction
from pathlib import Path


def get_file_extension(filename):
    return Path(filename).suffix


print("\n17. File extension:", get_file_extension("orders.csv"))


# 18. Reusable status summary
def status_summary(records):
    summary = {}

    for record in records:
        status = record["status"]
        summary[status] = summary.get(status, 0) + 1

    return summary


print("\n18. Status summary:", status_summary(pipeline_records))


# 19. Reusable null validation
def find_null_fields(record):
    return [
        key
        for key, value in record.items()
        if value is None
    ]


sample_record = {
    "id": 101,
    "name": "Ravi",
    "city": None
}

print("\n19. Null fields:", find_null_fields(sample_record))


# 20. Reusable record transformation
def add_load_metadata(record, load_date):
    transformed = record.copy()
    transformed["load_date"] = load_date

    return transformed


print(
    "\n20. Record with metadata:",
    add_load_metadata({"id": 101}, "2026-12-03")
)
