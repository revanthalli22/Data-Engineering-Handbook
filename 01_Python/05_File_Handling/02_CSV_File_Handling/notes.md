# Python File Handling – CSV Files

## 1. What Is CSV?

CSV stands for Comma-Separated Values.

It is a plain-text file format used to store tabular data.

Example `employees.csv`:

```csv
employee_id,name,department,salary
101,Rahul,IT,30000
102,Revanth,Data Engineering,40000
103,Anu,Finance,35000
```

Each row represents a record, and each column represents a field.

CSV is commonly used for:
- Data exports.
- Database extracts.
- Data migration.
- ETL ingestion.
- Reporting.

## 2. Python csv Module

Python provides a built-in `csv` module.

```python
import csv
```

No external installation is required.

## 3. Reading CSV – csv.reader()

`csv.reader()` reads rows as lists.

```python
import csv

with open("employees.csv", "r", newline="", encoding="utf-8") as file:
    reader = csv.reader(file)

    for row in reader:
        print(row)
```

Output:

```text
['employee_id', 'name', 'department', 'salary']
['101', 'Rahul', 'IT', '30000']
['102', 'Revanth', 'Data Engineering', '40000']
['103', 'Anu', 'Finance', '35000']
```

Notice that CSV values are returned as strings by default.

## 4. Skipping the Header

Use `next()` to skip the first row.

```python
import csv

with open("employees.csv", "r", newline="", encoding="utf-8") as file:
    reader = csv.reader(file)

    next(reader)

    for row in reader:
        print(row)
```

## 5. Reading CSV – csv.DictReader()

`DictReader` reads each row as a dictionary using the header names as keys.

```python
import csv

with open("employees.csv", "r", newline="", encoding="utf-8") as file:
    reader = csv.DictReader(file)

    for row in reader:
        print(row["name"])
```

Output:

```text
Rahul
Revanth
Anu
```

This is often easier when accessing named columns.

## 6. Writing CSV – csv.writer()

```python
import csv

with open("output.csv", "w", newline="", encoding="utf-8") as file:
    writer = csv.writer(file)

    writer.writerow(["id", "name"])

    writer.writerow([101, "Rahul"])
    writer.writerow([102, "Revanth"])
```

`writerow()` writes one row.

## 7. Writing Multiple Rows – writerows()

```python
import csv

rows = [
    ["id", "name"],
    [101, "Rahul"],
    [102, "Revanth"]
]

with open("output.csv", "w", newline="", encoding="utf-8") as file:
    writer = csv.writer(file)

    writer.writerows(rows)
```

`writerows()` writes multiple rows.

## 8. DictWriter

`DictWriter` writes dictionary records into a CSV file.

```python
import csv

records = [
    {"id": 101, "name": "Rahul"},
    {"id": 102, "name": "Revanth"}
]

with open("employees.csv", "w", newline="", encoding="utf-8") as file:
    fieldnames = ["id", "name"]

    writer = csv.DictWriter(file, fieldnames=fieldnames)

    writer.writeheader()
    writer.writerows(records)
```

## 9. Appending CSV Records

Use append mode.

```python
import csv

with open("employees.csv", "a", newline="", encoding="utf-8") as file:
    writer = csv.writer(file)

    writer.writerow([103, "Anu"])
```

Do not write the header again when appending to an existing CSV that already has one.

## 10. CSV Delimiters

CSV does not always use commas.

Example using a pipe delimiter:

```text
101|Rahul|IT
102|Revanth|Data Engineering
```

Read it using:

```python
import csv

with open("employees.txt", "r", newline="", encoding="utf-8") as file:
    reader = csv.reader(file, delimiter="|")

    for row in reader:
        print(row)
```

## 11. Handling Quoted Values

CSV fields can contain delimiters, quotes and newlines when properly quoted.

The `csv` module handles standard CSV quoting rules.

For example:

```csv
id,description
101,"Sales, Inventory and Finance"
```

The description is one field even though it contains a comma.

## 12. Data Engineering Example

Read employee data and calculate total salary.

```python
import csv

total_salary = 0

with open("employees.csv", "r", newline="", encoding="utf-8") as file:
    reader = csv.DictReader(file)

    for row in reader:
        total_salary += int(row["salary"])

print(total_salary)
```

## 13. Common Mistakes

1. Forgetting `import csv`.
2. Forgetting `newline=""` when opening CSV files.
3. Treating values returned by `csv.reader()` as integers.
4. Writing a header repeatedly while appending.
5. Using the wrong delimiter.
6. Accessing a dictionary column with an incorrect header name.
7. Assuming all CSV files use commas.

## 14. Interview Questions and Answers

### Q1. What is CSV?

A text-based tabular file format where fields are separated by delimiters, commonly commas.

### Q2. Which module handles CSV files?

Python's built-in `csv` module.

### Q3. What is csv.reader()?

It reads CSV rows as lists.

### Q4. What is DictReader?

It reads rows as dictionaries using the header row as field names by default.

### Q5. Difference between reader and DictReader?

`reader()` returns lists; `DictReader()` returns dictionaries.

### Q6. What is csv.writer()?

It writes rows to a CSV file.

### Q7. Difference between writerow and writerows?

`writerow()` writes one row; `writerows()` writes multiple rows.

### Q8. What is DictWriter?

It writes dictionaries to CSV using specified field names.

### Q9. Why use newline=""?

It allows the CSV module to manage newline handling consistently and helps avoid extra blank lines, particularly on Windows.

### Q10. How do you skip the header?

Use `next(reader)`.

### Q11. Are CSV values automatically converted into integers?

No. Values are normally read as strings and must be converted when needed.

### Q12. How do you read a pipe-delimited file?

Use `csv.reader(file, delimiter="|")`.

### Q13. Why is CSV important in Data Engineering?

It is commonly used for batch ingestion, source extracts, data exchange and migration.

### Q14. How do you handle a large CSV file?

Iterate over rows rather than loading all rows into a list. For more advanced processing, use chunked tools such as pandas.

## Quick Revision

- `csv.reader()` – Read rows as lists.
- `csv.DictReader()` – Read rows as dictionaries.
- `csv.writer()` – Write rows.
- `csv.DictWriter()` – Write dictionaries.
- `writerow()` – Write one row.
- `writerows()` – Write multiple rows.
- `next()` – Skip a header row.
- `delimiter` – Specify a separator.
