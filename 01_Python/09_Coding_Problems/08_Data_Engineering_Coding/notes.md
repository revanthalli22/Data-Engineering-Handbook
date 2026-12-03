# Data Engineering Coding Problems – Python

## 1. Why practise Data Engineering coding?

Data Engineers frequently work with:
- Large collections of records.
- JSON and API responses.
- CSV files.
- Duplicate records.
- Missing and invalid values.
- Batch processing.
- Data validation.
- Aggregations and transformations.

Python coding questions often test whether you can solve these problems using lists, dictionaries, sets, functions, and file handling.

## 2. Record validation

A source record might contain:

```python
record = {
    "customer_id": 101,
    "name": "Ravi",
    "city": "Chennai"
}
```

A validation function checks required fields before processing.

Important checks:
- Required field exists.
- Value is not missing.
- Data type is correct.
- Business rules are satisfied.

## 3. Duplicate detection

Use a set to track previously processed business keys.

```python
ids = [101, 102, 101]
seen = set()
duplicates = []

for value in ids:
    if value in seen:
        duplicates.append(value)
    else:
        seen.add(value)

print(duplicates)
```

Output: `[101]`

## 4. JSON processing

API responses commonly contain nested dictionaries and lists.

```python
response = {
    "status": "success",
    "data": {
        "customer_id": 101,
        "name": "Ravi"
    }
}

print(response["data"]["customer_id"])
```

Output: `101`

## 5. Flatten nested records

Flattening means converting nested structures into simpler records.

Example:

```python
record = {
    "customer": {"id": 101, "name": "Ravi"},
    "order": {"id": 5001, "amount": 1000}
}
```

Flattened record:

```python
{
    "customer_id": 101,
    "customer_name": "Ravi",
    "order_id": 5001,
    "amount": 1000
}
```

## 6. Batch processing

Batch processing divides records into smaller groups.

For example, 1,000 records processed in batches of 200 results in five batches.

This is useful when processing data with APIs, databases, and ETL pipelines.

## 7. Incremental processing

Incremental processing identifies new or changed records instead of reprocessing all historical data.

A common approach compares timestamps:

```python
record["updated_at"] > last_load_timestamp
```

Production CDC systems may use log positions, change tables, sequence numbers, or source-specific mechanisms instead.

## 8. Aggregation

Common examples:
- Records per customer.
- Total sales per region.
- Successful and failed records.
- Record counts per source.
- Total amount per batch.

## 9. Data quality checks

Examples:
- Null checks.
- Duplicate checks.
- Required-column checks.
- Data type validation.
- Business-rule validation.
- Source-to-target count reconciliation.

## 10. Interview questions

1. How do you remove duplicate records? Use a set, dictionary, or Pandas duplicate handling.
2. How do you validate JSON records? Check required keys, values, and expected types.
3. How do you process large records? Use batching or streaming instead of loading everything into memory.
4. What is incremental loading? Processing only new or changed records.
5. What is data quality? The degree to which data meets correctness, completeness, consistency, and other requirements.
6. What is record reconciliation? Comparing source and target record counts or other control totals.
7. What is flattening? Converting nested structures into a simpler structure.
8. What is idempotency? Repeating an operation produces the same final result without unintended duplicate effects.
9. What is a reject record? A record that fails validation or processing rules.
10. Why use logging? To record execution information, errors, and operational events.
