# Data Engineering Coding – Practice Solutions

## Q1. Validate that customer_id and name are present.

```python
def validate(record):
    return (
        record.get("customer_id") is not None
        and record.get("name") is not None
    )

print(validate({"customer_id": 101, "name": "Ravi"}))
```
Output: `True`

## Q2. Separate valid and invalid records.

```python
records = [
    {"id": 1, "name": "Ravi"},
    {"id": 2, "name": None},
    {"id": None, "name": "Priya"}
]

valid = [
    r for r in records
    if r.get("id") is not None and r.get("name") is not None
]

invalid = [r for r in records if r not in valid]

print("Valid:", valid)
print("Invalid:", invalid)
```
Output:
```text
Valid: [{'id': 1, 'name': 'Ravi'}]
Invalid: [{'id': 2, 'name': None}, {'id': None, 'name': 'Priya'}]
```

## Q3. Find duplicate customer IDs.

```python
ids = [101, 102, 101, 103, 102]
seen = set()
duplicates = set()

for value in ids:
    if value in seen:
        duplicates.add(value)
    seen.add(value)

print(sorted(duplicates))
```
Output: `[101, 102]`

## Q4. Count SUCCESS and FAILED records.

```python
from collections import Counter

statuses = ["SUCCESS", "FAILED", "SUCCESS", "SUCCESS"]
print(dict(Counter(statuses)))
```
Output: `{'SUCCESS': 3, 'FAILED': 1}`

## Q5. Calculate sales by customer.

```python
records = [
    {"customer_id": 101, "amount": 1000},
    {"customer_id": 102, "amount": 2000},
    {"customer_id": 101, "amount": 500}
]

result = {}

for row in records:
    key = row["customer_id"]
    result[key] = result.get(key, 0) + row["amount"]

print(result)
```
Output: `{101: 1500, 102: 2000}`

## Q6. Flatten a nested customer and order record.

```python
record = {
    "customer": {"id": 101, "name": "Ravi"},
    "order": {"id": 5001, "amount": 1000}
}

result = {
    "customer_id": record["customer"]["id"],
    "customer_name": record["customer"]["name"],
    "order_id": record["order"]["id"],
    "amount": record["order"]["amount"]
}

print(result)
```
Output:
```text
{'customer_id': 101, 'customer_name': 'Ravi', 'order_id': 5001, 'amount': 1000}
```

## Q7. Process records in batches of two.

```python
records = [1, 2, 3, 4, 5]
batch_size = 2

for start in range(0, len(records), batch_size):
    print(records[start:start + batch_size])
```
Output:
```text
[1, 2]
[3, 4]
[5]
```

## Q8. Find records updated after the previous load date.

```python
records = [
    {"id": 1, "date": "2026-12-01"},
    {"id": 2, "date": "2026-12-03"},
    {"id": 3, "date": "2026-12-05"}
]

last_load = "2026-12-02"

result = [r for r in records if r["date"] > last_load]

print(result)
```
Output:
```text
[{'id': 2, 'date': '2026-12-03'}, {'id': 3, 'date': '2026-12-05'}]
```

## Q9. Find missing required columns.

```python
actual = ["id", "name"]
required = ["id", "name", "city"]

missing = [column for column in required if column not in actual]

print(missing)
```
Output: `['city']`

## Q10. Check source and target record counts.

```python
source_count = 1000
target_count = 950

print("MATCH" if source_count == target_count else "MISMATCH")
```
Output: `MISMATCH`

## Q11. Identify null fields.

```python
record = {"id": 101, "name": "Ravi", "city": None}

result = [key for key, value in record.items() if value is None]

print(result)
```
Output: `['city']`

## Q12. Create a pipeline summary.

```python
runs = [
    {"name": "Sales", "status": "SUCCESS"},
    {"name": "Sales", "status": "FAILED"},
    {"name": "Inventory", "status": "SUCCESS"}
]

summary = {}

for row in runs:
    name = row["name"]

    if name not in summary:
        summary[name] = {"SUCCESS": 0, "FAILED": 0}

    summary[name][row["status"]] += 1

print(summary)
```
Output:
```text
{'Sales': {'SUCCESS': 1, 'FAILED': 1}, 'Inventory': {'SUCCESS': 1, 'FAILED': 0}}
```

## Q13. Separate orders with negative amounts.

```python
orders = [
    {"id": 1, "amount": 100},
    {"id": 2, "amount": -50}
]

valid = [r for r in orders if r["amount"] >= 0]
invalid = [r for r in orders if r["amount"] < 0]

print(valid)
print(invalid)
```
Output:
```text
[{'id': 1, 'amount': 100}]
[{'id': 2, 'amount': -50}]
```

## Q14. Deduplicate records by business key, keeping the first.

```python
records = [
    {"id": 1, "name": "Ravi"},
    {"id": 1, "name": "Ravi Updated"},
    {"id": 2, "name": "Priya"}
]

seen = set()
result = []

for row in records:
    if row["id"] not in seen:
        result.append(row)
        seen.add(row["id"])

print(result)
```
Output:
```text
[{'id': 1, 'name': 'Ravi'}, {'id': 2, 'name': 'Priya'}]
```

## Q15. Create a simple transformation function.

```python
def transform(record):
    result = record.copy()
    result["name"] = result["name"].strip().upper()
    return result

print(transform({"id": 1, "name": " ravi "}))
```
Output:
```text
{'id': 1, 'name': 'RAVI'}
```

## Q16. Calculate the number of records per batch.

```python
batches = [[1, 2, 3], [4, 5], [6]]

print([len(batch) for batch in batches])
```
Output: `[3, 2, 1]`

## Q17. Explain idempotency.

**Answer:** An operation is idempotent when executing it multiple times produces the same final result as executing it once, without unintended duplicate effects. For example, a properly designed upsert using a stable business key can be idempotent.

## Q18. Explain incremental loading.

**Answer:** Incremental loading processes only new or changed records since the previous successful load, instead of reloading all historical records.

## Q19. Explain batch processing.

**Answer:** Batch processing divides a large dataset into smaller groups and processes them sequentially or concurrently, depending on the design.

## Q20. Design a simple ETL function.

```python
def run_etl(records):
    valid = []

    for record in records:
        if record.get("id") is None or record.get("name") is None:
            continue

        transformed = record.copy()
        transformed["name"] = transformed["name"].strip().upper()
        valid.append(transformed)

    return valid

source = [
    {"id": 1, "name": " ravi "},
    {"id": 2, "name": None},
    {"id": 3, "name": " priya "}
]

print(run_etl(source))
```
Output:
```text
[{'id': 1, 'name': 'RAVI'}, {'id': 3, 'name': 'PRIYA'}]
```
