# ============================================================
# PYTHON FILE HANDLING - TEXT FILES
# ============================================================

# Example 01: Create and write a file

file = open("sample.txt", "w", encoding="utf-8")
file.write("Hello Python")
file.close()


# Example 02: Read a file

file = open("sample.txt", "r", encoding="utf-8")
content = file.read()
print(content)
file.close()


# Example 03: Write multiple lines

file = open("sample.txt", "w", encoding="utf-8")
file.write("Python\n")
file.write("SQL\n")
file.write("PySpark\n")
file.close()


# Example 04: Read one line

file = open("sample.txt", "r", encoding="utf-8")
print(file.readline())
file.close()


# Example 05: Read all lines

file = open("sample.txt", "r", encoding="utf-8")
print(file.readlines())
file.close()


# Example 06: Read a fixed number of characters

file = open("sample.txt", "r", encoding="utf-8")
print(file.read(6))
file.close()


# Example 07: Append content

file = open("sample.txt", "a", encoding="utf-8")
file.write("Data Engineering\n")
file.close()


# Example 08: Iterate line by line

file = open("sample.txt", "r", encoding="utf-8")

for line in file:
    print(line.strip())

file.close()


# Example 09: File pointer

file = open("sample.txt", "r", encoding="utf-8")

print(file.tell())

file.read(5)

print(file.tell())

file.seek(0)

print(file.tell())

file.close()


# Example 10: Check file status

file = open("sample.txt", "r", encoding="utf-8")

print(file.closed)

file.close()

print(file.closed)


# Example 11: Exclusive file creation

file = open("new_file.txt", "x", encoding="utf-8")
file.write("New file created")
file.close()


# Example 12: Read and write mode

file = open("sample.txt", "r+", encoding="utf-8")

print(file.read())

file.close()


# Example 13: Append pipeline log

file = open("pipeline_log.txt", "a", encoding="utf-8")

file.write("Sales pipeline completed\n")

file.close()


# Example 14: Count lines

file = open("sample.txt", "r", encoding="utf-8")

line_count = 0

for line in file:
    line_count += 1

file.close()

print("Total lines:", line_count)


# Example 15: Count words

file = open("sample.txt", "r", encoding="utf-8")

content = file.read()

file.close()

words = content.split()

print("Total words:", len(words))


# Example 16: Search for a keyword

file = open("sample.txt", "r", encoding="utf-8")

content = file.read()

file.close()

if "Python" in content:
    print("Keyword found")
else:
    print("Keyword not found")


# Example 17: Write pipeline status

file = open("pipeline_status.txt", "w", encoding="utf-8")

file.write("Pipeline: Sales_Load\n")
file.write("Status: SUCCESS\n")

file.close()


# Example 18: Delete a file safely

import os

if os.path.exists("new_file.txt"):
    os.remove("new_file.txt")
    print("File deleted")
else:
    print("File not found")


# Example 19: Copy text content manually

source = open("sample.txt", "r", encoding="utf-8")
content = source.read()
source.close()

target = open("sample_copy.txt", "w", encoding="utf-8")
target.write(content)
target.close()


# Example 20: Count successful pipeline records

file = open("pipeline_status.txt", "r", encoding="utf-8")

content = file.read()

file.close()

print("SUCCESS" in content)
