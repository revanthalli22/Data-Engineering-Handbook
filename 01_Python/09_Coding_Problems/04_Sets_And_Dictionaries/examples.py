# Sets and Dictionaries – Python Coding Examples

# 01. Remove duplicates
values = [1, 2, 2, 3, 3]
print("01.", set(values))

# 02. Set union
a, b = {1, 2, 3}, {3, 4, 5}
print("\n02.", sorted(a | b))

# 03. Intersection
print("\n03.", sorted(a & b))

# 04. Difference
print("\n04.", sorted(a - b))

# 05. Symmetric difference
print("\n05.", sorted(a ^ b))

# 06. Membership
print("\n06.", 2 in a)

# 07. Character frequency
text = "banana"
frequency = {}

for ch in text:
    frequency[ch] = frequency.get(ch, 0) + 1

print("\n07.", frequency)

# 08. Word frequency
sentence = "data engineering data"
counts = {}

for word in sentence.split():
    counts[word] = counts.get(word, 0) + 1

print("\n08.", counts)

# 09. First repeated value
values = [1, 2, 3, 2, 4]
seen = set()
result = None

for value in values:
    if value in seen:
        result = value
        break
    seen.add(value)

print("\n09.", result)

# 10. First non-repeated value
values = [4, 5, 4, 6, 5]
frequency = {}

for value in values:
    frequency[value] = frequency.get(value, 0) + 1

result = next((x for x in values if frequency[x] == 1), None)
print("\n10.", result)

# 11. Two sum
values = [2, 7, 11, 15]
target = 9
seen = {}
result = None

for index, value in enumerate(values):
    complement = target - value

    if complement in seen:
        result = (seen[complement], index)
        break

    seen[value] = index

print("\n11.", result)

# 12. Group words by first letter
words = ["apple", "ant", "ball", "bat"]
grouped = {}

for word in words:
    key = word[0]
    grouped.setdefault(key, []).append(word)

print("\n12.", grouped)

# 13. Invert a dictionary
data = {"A": 1, "B": 2}
print("\n13.", {value: key for key, value in data.items()})

# 14. Find common customer IDs
source_a = {101, 102, 103}
source_b = {102, 103, 104}
print("\n14.", sorted(source_a & source_b))

# 15. Find IDs only in source A
print("\n15.", sorted(source_a - source_b))

# 16. Count pipeline statuses
statuses = ["SUCCESS", "FAILED", "SUCCESS"]
counts = {}

for status in statuses:
    counts[status] = counts.get(status, 0) + 1

print("\n16.", counts)

# 17. Sort dictionary by value
sales = {"Ravi": 1000, "Priya": 3000, "Arun": 2000}
print("\n17.", sorted(sales.items(), key=lambda item: item[1], reverse=True))

# 18. Merge dictionaries
a = {"id": 101, "name": "Ravi"}
b = {"city": "Chennai"}
print("\n18.", {**a, **b})

# 19. Find duplicate IDs
ids = [101, 102, 101, 103, 102]
seen = set()
duplicates = set()

for value in ids:
    if value in seen:
        duplicates.add(value)
    seen.add(value)

print("\n19.", sorted(duplicates))

# 20. Build dictionary from two lists
keys = ["id", "name"]
values = [101, "Ravi"]
print("\n20.", dict(zip(keys, values)))
