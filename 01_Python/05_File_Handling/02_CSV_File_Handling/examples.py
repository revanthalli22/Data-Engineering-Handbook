# ============================================================
# PYTHON FILE HANDLING - CSV
# ============================================================

import csv


# Example 01: Create a CSV file

with open("employees.csv", "w", newline="", encoding="utf-8") as file:
    writer = csv.writer(file)

    writer.writerow(["id", "name", "department"])
    writer.writerow([101, "Rahul", "IT"])
    writer.writerow([102, "Revanth", "Data Engineering"])


# Example 02: Read CSV using reader

with open("employees.csv", "r", newline="", encoding="utf-8") as file:
    reader = csv.reader(file)

    for row in reader:
        print(row)


# Example 03: Skip header

with open("employees.csv", "r", newline="", encoding="utf-8") as file:
    reader = csv.reader(file)

    next(reader)

    for row in reader:
        print(row)


# Example 04: Read CSV using DictReader

with open("employees.csv", "r", newline="", encoding="utf-8") as file:
    reader = csv.DictReader(file)

    for row in reader:
        print(row["name"])


# Example 05: Write one row

with open("output.csv", "w", newline="", encoding="utf-8") as file:
    writer = csv.writer(file)

    writer.writerow(["id", "name"])
    writer.writerow([101, "Rahul"])


# Example 06: Write multiple rows

rows = [
    ["id", "name"],
    [101, "Rahul"],
    [102, "Revanth"],
    [103, "Anu"]
]

with open("output.csv", "w", newline="", encoding="utf-8") as file:
    writer = csv.writer(file)

    writer.writerows(rows)


# Example 07: Write dictionaries

records = [
    {"id": 101, "name": "Rahul"},
    {"id": 102, "name": "Revanth"}
]

with open("employees_dict.csv", "w", newline="", encoding="utf-8") as file:
    fieldnames = ["id", "name"]

    writer = csv.DictWriter(file, fieldnames=fieldnames)

    writer.writeheader()
    writer.writerows(records)


# Example 08: Append a row

with open("employees.csv", "a", newline="", encoding="utf-8") as file:
    writer = csv.writer(file)

    writer.writerow([103, "Anu", "Finance"])


# Example 09: Count records

count = 0

with open("employees.csv", "r", newline="", encoding="utf-8") as file:
    reader = csv.DictReader(file)

    for row in reader:
        count += 1

print("Total records:", count)


# Example 10: Calculate total salary

with open("salary.csv", "w", newline="", encoding="utf-8") as file:
    writer = csv.writer(file)

    writer.writerow(["name", "salary"])
    writer.writerow(["Rahul", 30000])
    writer.writerow(["Revanth", 40000])

total_salary = 0

with open("salary.csv", "r", newline="", encoding="utf-8") as file:
    reader = csv.DictReader(file)

    for row in reader:
        total_salary += int(row["salary"])

print("Total salary:", total_salary)


# Example 11: Filter records by department

with open("employees.csv", "r", newline="", encoding="utf-8") as file:
    reader = csv.DictReader(file)

    for row in reader:
        if row["department"] == "IT":
            print(row["name"])


# Example 12: Pipe-delimited data

with open("pipe_data.txt", "w", encoding="utf-8") as file:
    file.write("101|Rahul|IT\n")
    file.write("102|Revanth|Data Engineering\n")

with open("pipe_data.txt", "r", newline="", encoding="utf-8") as file:
    reader = csv.reader(file, delimiter="|")

    for row in reader:
        print(row)


# Example 13: Create CSV from transformed records

records = [
    {"id": 101, "name": "rahul"},
    {"id": 102, "name": "revanth"}
]

transformed = []

for record in records:
    transformed.append({
        "id": record["id"],
        "name": record["name"].upper()
    })

with open("transformed.csv", "w", newline="", encoding="utf-8") as file:
    writer = csv.DictWriter(file, fieldnames=["id", "name"])

    writer.writeheader()
    writer.writerows(transformed)


# Example 14: Filter and write valid records

records = [
    {"id": 101, "name": "Rahul"},
    {"id": None, "name": "Invalid"},
    {"id": 103, "name": "Anu"}
]

valid_records = [
    record for record in records
    if record["id"] is not None
]

with open("valid_records.csv", "w", newline="", encoding="utf-8") as file:
    writer = csv.DictWriter(file, fieldnames=["id", "name"])

    writer.writeheader()
    writer.writerows(valid_records)


# Example 15: Read and calculate record totals

with open("sales.csv", "w", newline="", encoding="utf-8") as file:
    writer = csv.writer(file)

    writer.writerow(["order_id", "amount"])
    writer.writerow([1, 1000])
    writer.writerow([2, 2000])
    writer.writerow([3, 3000])

total = 0
count = 0

with open("sales.csv", "r", newline="", encoding="utf-8") as file:
    reader = csv.DictReader(file)

    for row in reader:
        total += int(row["amount"])
        count += 1

print("Records:", count)
print("Total sales:", total)
