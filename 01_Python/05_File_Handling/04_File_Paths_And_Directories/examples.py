# ============================================================
# PYTHON FILE HANDLING - PATHS AND DIRECTORIES
# ============================================================

import os
from pathlib import Path


# Example 01: Current working directory

print(os.getcwd())


# Example 02: List directory contents

print(os.listdir("."))


# Example 03: Create a directory

os.makedirs("output", exist_ok=True)

print("Directory created")


# Example 04: Create nested directories

os.makedirs("output/reports/daily", exist_ok=True)

print("Nested directories created")


# Example 05: Join paths using os.path.join

file_path = os.path.join("output", "employees.csv")

print(file_path)


# Example 06: Check whether a path exists

print(os.path.exists("output"))


# Example 07: Check whether a path is a directory

print(os.path.isdir("output"))


# Example 08: Check whether a path is a file

print(os.path.isfile("output/employees.csv"))


# Example 09: Change working directory

original_directory = os.getcwd()

os.chdir("output")

print(os.getcwd())

os.chdir(original_directory)


# Example 10: Create a file using pathlib

file_path = Path("output/sample.txt")

file_path.write_text("Hello Python", encoding="utf-8")

print("File created")


# Example 11: Read a file using pathlib

content = file_path.read_text(encoding="utf-8")

print(content)


# Example 12: Get filename and extension

path = Path("data/employees.csv")

print(path.name)
print(path.stem)
print(path.suffix)


# Example 13: Get parent directory

print(path.parent)


# Example 14: Current directory using pathlib

print(Path.cwd())


# Example 15: Home directory

print(Path.home())


# Example 16: List files using pathlib

folder = Path("output")

for item in folder.iterdir():
    print(item.name)


# Example 17: Find CSV files

folder = Path("data")

if folder.exists():
    for file in folder.glob("*.csv"):
        print(file.name)


# Example 18: Recursive file search

folder = Path("output")

for file in folder.rglob("*.txt"):
    print(file)


# Example 19: Create directory using pathlib

folder = Path("archive/daily")

folder.mkdir(parents=True, exist_ok=True)

print("Archive directory created")


# Example 20: Delete a file safely

file_path = Path("output/sample.txt")

if file_path.is_file():
    file_path.unlink()
    print("File deleted")
else:
    print("File not found")


# Example 21: Check file extension

path = Path("sales.csv")

if path.suffix == ".csv":
    print("CSV file")


# Example 22: Discover input files for ETL

input_folder = Path("input")

if input_folder.exists():
    for file in input_folder.glob("*.csv"):
        print("Ready for ingestion:", file.name)


# Example 23: Build a daily output path

base_folder = Path("output")

daily_folder = base_folder / "daily"

daily_folder.mkdir(parents=True, exist_ok=True)

output_file = daily_folder / "sales.csv"

print(output_file)


# Example 24: Get file size

if output_file.exists():
    print(output_file.stat().st_size)

