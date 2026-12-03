# CSV File Handling – Practice Questions and Solutions

## Beginner Questions

### Q1. Create a CSV file with two records.

```python
import csv

with open("employees.csv", "w", newline="", encoding="utf-8") as file:
    writer = csv.writer(file)

    writer.writerow(["id", "name"])
    writer.writerow([101, "Rahul"])
    writer.writerow([102, "Revanth"])
```

Expected CSV:

```csv
id,name
101,Rahul
102,Revanth
```

### Q2. Read a CSV file.

Assume `employees.csv` contains:

```csv
id,name
101,Rahul
102,Revanth
```

```python
import csv

with open("employees.csv", "r", newline="", encoding="utf-8") as file:
    reader = csv.reader(file)

    for row in reader:
        print(row)
```

Output:

```text
['id', 'name']
['101', 'Rahul']
['102', 'Revanth']
```

### Q3. Read a CSV using DictReader.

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
```

### Q4. Skip the header.

```python
import csv

with open("employees.csv", "r", newline="", encoding="utf-8") as file:
    reader = csv.reader(file)

    next(reader)

    for row in reader:
        print(row)
```

Output:

```text
['101', 'Rahul']
['102', 'Revanth']
```

### Q5. Write multiple records.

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

print("CSV created")
```

Output:

```text
CSV created
```

## Intermediate Questions

### Q6. Append a new record.

```python
import csv

with open("employees.csv", "a", newline="", encoding="utf-8") as file:
    writer = csv.writer(file)

    writer.writerow([103, "Anu"])

print("Record added")
```

Output:

```text
Record added
```

### Q7. Count CSV records.

```python
import csv

count = 0

with open("employees.csv", "r", newline="", encoding="utf-8") as file:
    reader = csv.DictReader(file)

    for row in reader:
        count += 1

print(count)
```

Output for three records:

```text
3
```

### Q8. Calculate total sales.

Assume:

```csv
order_id,amount
1,1000
2,2000
3,3000
```

```python
import csv

total = 0

with open("sales.csv", "r", newline="", encoding="utf-8") as file:
    reader = csv.DictReader(file)

    for row in reader:
        total += int(row["amount"])

print(total)
```

Output:

```text
6000
```

### Q9. Filter IT employees.

```python
import csv

with open("employees.csv", "r", newline="", encoding="utf-8") as file:
    reader = csv.DictReader(file)

    for row in reader:
        if row["department"] == "IT":
            print(row["name"])
```

For a file containing Rahul in IT and Revanth in Data Engineering:

```text
Rahul
```

### Q10. Write dictionaries to CSV.

```python
import csv

records = [
    {"id": 101, "name": "Rahul"},
    {"id": 102, "name": "Revanth"}
]

with open("output.csv", "w", newline="", encoding="utf-8") as file:
    writer = csv.DictWriter(file, fieldnames=["id", "name"])

    writer.writeheader()
    writer.writerows(records)

print("Completed")
```

Output:

```text
Completed
```

## Data Engineering Questions

### Q11. Read a sales CSV and count records.

```python
import csv

count = 0

with open("sales.csv", "r", newline="", encoding="utf-8") as file:
    reader = csv.DictReader(file)

    for row in reader:
        count += 1

print("Records:", count)
```

Output for three records:

```text
Records: 3
```

### Q12. Filter valid records and write them to another CSV.

```python
import csv

records = [
    {"id": 101, "name": "Rahul"},
    {"id": None, "name": "Invalid"},
    {"id": 103, "name": "Anu"}
]

valid_records = [
    record for record in records
    if record["id"] is not None
]

with open("valid.csv", "w", newline="", encoding="utf-8") as file:
    writer = csv.DictWriter(file, fieldnames=["id", "name"])

    writer.writeheader()
    writer.writerows(valid_records)

print("Valid records:", len(valid_records))
```

Output:

```text
Valid records: 2
```

### Q13. Calculate total sales and record count.

```python
import csv

total = 0
count = 0

with open("sales.csv", "r", newline="", encoding="utf-8") as file:
    reader = csv.DictReader(file)

    for row in reader:
        total += int(row["amount"])
        count += 1

print("Count:", count)
print("Total:", total)
```

Output for three records totaling 6000:

```text
Count: 3
Total: 6000
```

## Interview Questions and Answers

1. **What is CSV?**  
   A text-based format for storing tabular records.

2. **Which module is used?**  
   The built-in `csv` module.

3. **What does reader() return?**  
   Rows as lists.

4. **What does DictReader() return?**  
   Rows as dictionaries.

5. **What is writer()?**  
   A CSV writer object that writes rows.

6. **What is DictWriter()?**  
   A writer that maps dictionary keys to CSV columns.

7. **What is writerow()?**  
   Writes one row.

8. **What is writerows()?**  
   Writes multiple rows.

9. **Why newline=""?**  
   It lets the CSV module handle newline characters consistently.

10. **How do you skip a header?**  
    Use `next(reader)`.

11. **Are values automatically numeric?**  
    No. They are generally read as strings.

12. **How do you handle a different delimiter?**  
    Pass the appropriate `delimiter` argument.

13. **How do you process large CSV files?**  
    Iterate through rows rather than loading all records at once.

14. **What is a Data Engineering use case?**  
    Ingesting source extracts and producing transformed CSV output.

## Revision Challenge

Read a sales CSV and:
- Count records.
- Calculate total amount.
- Calculate average amount.

Expected output:

```text
Records: 3
Total: 6000
Average: 2000.0
```

Solution:

```python
import csv

count = 0
total = 0

with open("sales.csv", "r", newline="", encoding="utf-8") as file:
    reader = csv.DictReader(file)

    for row in reader:
        amount = int(row["amount"])

        total += amount
        count += 1

average = total / count if count > 0 else 0

print("Records:", count)
print("Total:", total)
print("Average:", average)
```
