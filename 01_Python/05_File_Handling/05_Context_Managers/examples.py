# ============================================================
# PYTHON FILE HANDLING - CONTEXT MANAGERS
# ============================================================

from contextlib import contextmanager


# Example 01: Read file using with

with open("sample.txt", "w", encoding="utf-8") as file:
    file.write("Hello Python")

with open("sample.txt", "r", encoding="utf-8") as file:
    print(file.read())


# Example 02: Write file using with

with open("sample.txt", "w", encoding="utf-8") as file:
    file.write("Data Engineering")

print("File written")


# Example 03: Check file closed automatically

with open("sample.txt", "r", encoding="utf-8") as file:
    print(file.closed)

print(file.closed)


# Example 04: Read line by line

with open("sample.txt", "w", encoding="utf-8") as file:
    file.write("Python\n")
    file.write("SQL\n")
    file.write("PySpark\n")

with open("sample.txt", "r", encoding="utf-8") as file:
    for line in file:
        print(line.strip())


# Example 05: Append log

with open("pipeline.log", "a", encoding="utf-8") as file:
    file.write("Pipeline completed\n")


# Example 06: Copy between two files

with open("source.txt", "w", encoding="utf-8") as file:
    file.write("Data Engineering")

with open("source.txt", "r", encoding="utf-8") as source, 
     open("target.txt", "w", encoding="utf-8") as target:

    target.write(source.read())

print("Copy completed")


# Example 07: Read CSV with context manager

import csv

with open("employees.csv", "w", newline="", encoding="utf-8") as file:
    writer = csv.writer(file)

    writer.writerow(["id", "name"])
    writer.writerow([101, "Rahul"])

with open("employees.csv", "r", newline="", encoding="utf-8") as file:
    reader = csv.DictReader(file)

    for row in reader:
        print(row)


# Example 08: Read JSON with context manager

import json

data = {
    "id": 101,
    "name": "Revanth"
}

with open("employee.json", "w", encoding="utf-8") as file:
    json.dump(data, file)

with open("employee.json", "r", encoding="utf-8") as file:
    employee = json.load(file)

print(employee)


# Example 09: Handle file-not-found errors

try:
    with open("missing.txt", "r", encoding="utf-8") as file:
        print(file.read())
except FileNotFoundError:
    print("File not found")


# Example 10: Custom context manager class

class Demo:

    def __enter__(self):
        print("Entering")
        return self

    def __exit__(self, exc_type, exc_value, traceback):
        print("Exiting")

with Demo():
    print("Inside block")


# Example 11: Custom file manager

class FileManager:

    def __init__(self, filename, mode):
        self.filename = filename
        self.mode = mode

    def __enter__(self):
        self.file = open(
            self.filename,
            self.mode,
            encoding="utf-8"
        )

        return self.file

    def __exit__(self, exc_type, exc_value, traceback):
        self.file.close()

with FileManager("custom.txt", "w") as file:
    file.write("Custom context manager")


# Example 12: Generator-based context manager

@contextmanager
def managed_resource():

    print("Setup")

    try:
        yield
    finally:
        print("Cleanup")

with managed_resource():
    print("Working")


# Example 13: Log processing

with open("pipeline.log", "a", encoding="utf-8") as file:
    file.write("Sales pipeline SUCCESS\n")

with open("pipeline.log", "r", encoding="utf-8") as file:
    content = file.read()

print("SUCCESS" in content)


# Example 14: Process source and target

with open("source.txt", "r", encoding="utf-8") as source, 
     open("processed.txt", "w", encoding="utf-8") as target:

    for line in source:
        target.write(line.upper())

print("Transformation completed")


# Example 15: Count records safely

with open("sample.txt", "r", encoding="utf-8") as file:
    count = sum(1 for line in file if line.strip())

print("Records:", count)

