# Lists and Tuples – Python Coding Examples

# 01. Find list sum
numbers = [10, 20, 30]
print("01.", sum(numbers))

# 02. Find maximum without max()
largest = numbers[0]
for n in numbers:
    if n > largest:
        largest = n
print("\n02.", largest)

# 03. Find minimum without min()
smallest = numbers[0]
for n in numbers:
    if n < smallest:
        smallest = n
print("\n03.", smallest)

# 04. Reverse a list
print("\n04.", numbers[::-1])

# 05. Remove duplicates preserving order
values = [1, 2, 1, 3, 2]
print("\n05.", list(dict.fromkeys(values)))

# 06. Second largest distinct value
values = [10, 40, 20, 40, 30]
unique = sorted(set(values))
print("\n06.", unique[-2])

# 07. Find common elements
a = [1, 2, 3]
b = [2, 3, 4]
print("\n07.", sorted(set(a) & set(b)))

# 08. Find elements only in first list
print("\n08.", sorted(set(a) - set(b)))

# 09. Count occurrences
values = [1, 2, 1, 3, 1]
print("\n09.", values.count(1))

# 10. Separate even and odd
values = [1, 2, 3, 4, 5, 6]
even = [x for x in values if x % 2 == 0]
odd = [x for x in values if x % 2 != 0]
print("\n10.", even, odd)

# 11. Flatten one-level nested list
nested = [[1, 2], [3, 4], [5]]
flat = [x for group in nested for x in group]
print("\n11.", flat)

# 12. Rotate list right by one
values = [1, 2, 3, 4]
print("\n12.", values[-1:] + values[:-1])

# 13. Find missing number from 1 to N
values = [1, 2, 4, 5]
n = 5
missing = n * (n + 1) // 2 - sum(values)
print("\n13.", missing)

# 14. Pair sum
values = [2, 7, 11, 15]
target = 9
pairs = []

for i in range(len(values)):
    for j in range(i + 1, len(values)):
        if values[i] + values[j] == target:
            pairs.append((values[i], values[j]))

print("\n14.", pairs)

# 15. Check list palindrome
values = [1, 2, 3, 2, 1]
print("\n15.", values == values[::-1])

# 16. Merge two sorted lists
a = [1, 3, 5]
b = [2, 4, 6]
print("\n16.", sorted(a + b))

# 17. Find intersection preserving first-list order
a = [3, 2, 1, 2]
b = [2, 3]
print("\n17.", [x for x in dict.fromkeys(a) if x in b])

# 18. Tuple unpacking
customer = (101, "Ravi", "Chennai")
customer_id, name, city = customer
print("\n18.", customer_id, name, city)

# 19. Swap values
a, b = 10, 20
a, b = b, a
print("\n19.", a, b)

# 20. Convert tuple to list and update
values = (10, 20, 30)
result = list(values)
result[1] = 99
print("\n20.", tuple(result))
