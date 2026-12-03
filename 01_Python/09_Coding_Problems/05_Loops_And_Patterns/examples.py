# Loops and Patterns – Python Examples

# 01. Print numbers
print("01.")
for i in range(1, 6):
    print(i)

# 02. Sum numbers
total = 0
for i in range(1, 6):
    total += i
print("\n02.", total)

# 03. Multiplication table
print("\n03.")
for i in range(1, 6):
    print(5, "x", i, "=", 5 * i)

# 04. Even numbers
print("\n04.", [i for i in range(1, 11) if i % 2 == 0])

# 05. Continue
print("\n05.")
for i in range(1, 6):
    if i == 3:
        continue
    print(i)

# 06. Break
print("\n06.")
for i in range(1, 6):
    if i == 4:
        break
    print(i)

# 07. Enumerate
print("\n07.")
for index, value in enumerate(["A", "B", "C"], start=1):
    print(index, value)

# 08. Zip
print("\n08.")
for name, city in zip(["Ravi", "Priya"], ["Chennai", "Mumbai"]):
    print(name, city)

# 09. Star triangle
print("\n09.")
for i in range(1, 5):
    print("*" * i)

# 10. Inverted star triangle
print("\n10.")
for i in range(4, 0, -1):
    print("*" * i)

# 11. Number triangle
print("\n11.")
for i in range(1, 5):
    print(" ".join(str(j) for j in range(1, i + 1)))

# 12. Repeated number triangle
print("\n12.")
for i in range(1, 5):
    print(str(i) * i)

# 13. Nested loop pairs
print("\n13.")
for i in range(1, 4):
    for j in range(1, 3):
        print(i, j)

# 14. Iterate nested list
nested = [[1, 2], [3, 4], [5, 6]]
print("\n14.")
for row in nested:
    for value in row:
        print(value)

# 15. Count occurrences
values = [1, 2, 1, 3, 1]
count = 0

for value in values:
    if value == 1:
        count += 1

print("\n15.", count)

# 16. Find first matching value
values = [10, 20, 30, 40]
target = 30
result = None

for value in values:
    if value == target:
        result = value
        break

print("\n16.", result)

# 17. Cartesian pairs
print("\n17.")
for a in [1, 2]:
    for b in ["A", "B"]:
        print(a, b)

# 18. Process records
records = [{"id": 1}, {"id": 2}, {"id": 3}]
print("\n18.")
for record in records:
    print(record["id"])

# 19. While loop
print("\n19.")
i = 1
while i <= 3:
    print(i)
    i += 1

# 20. Reverse counting
print("\n20.", list(range(5, 0, -1)))
