# Python Problem-Solving – Python Examples

# 01. Brute-force Two Sum
values = [2, 7, 11, 15]
target = 9
result = None

for i in range(len(values)):
    for j in range(i + 1, len(values)):
        if values[i] + values[j] == target:
            result = (i, j)
            break
    if result:
        break

print("01.", result)

# 02. Optimized Two Sum
seen = {}
result = None

for i, value in enumerate(values):
    complement = target - value
    if complement in seen:
        result = (seen[complement], i)
        break
    seen[value] = i

print("\n02.", result)

# 03. Two pointers: pair sum in sorted list
values = [1, 2, 4, 6, 8]
target = 10
left, right = 0, len(values) - 1
result = None

while left < right:
    total = values[left] + values[right]

    if total == target:
        result = (values[left], values[right])
        break
    elif total < target:
        left += 1
    else:
        right -= 1

print("\n03.", result)

# 04. Reverse list using two pointers
values = [1, 2, 3, 4]
left, right = 0, len(values) - 1

while left < right:
    values[left], values[right] = values[right], values[left]
    left += 1
    right -= 1

print("\n04.", values)

# 05. Palindrome using two pointers
text = "madam"
left, right = 0, len(text) - 1
is_palindrome = True

while left < right:
    if text[left] != text[right]:
        is_palindrome = False
        break
    left += 1
    right -= 1

print("\n05.", is_palindrome)

# 06. Sliding window: maximum sum of 3 consecutive values
values = [2, 1, 5, 1, 3, 2]
k = 3

window_sum = sum(values[:k])
maximum = window_sum

for i in range(k, len(values)):
    window_sum += values[i] - values[i - k]
    maximum = max(maximum, window_sum)

print("\n06.", maximum)

# 07. Prefix sums
values = [2, 4, 6, 8]
prefix = []

running_total = 0
for value in values:
    running_total += value
    prefix.append(running_total)

print("\n07.", prefix)

# 08. Range sum using prefix sums
left, right = 1, 3
range_sum = prefix[right] - (prefix[left - 1] if left > 0 else 0)
print("\n08.", range_sum)

# 09. Binary search
values = [10, 20, 30, 40, 50]
target = 40
left, right = 0, len(values) - 1
result = -1

while left <= right:
    mid = (left + right) // 2

    if values[mid] == target:
        result = mid
        break
    elif values[mid] < target:
        left = mid + 1
    else:
        right = mid - 1

print("\n09.", result)

# 10. Find second largest distinct value
values = [10, 40, 20, 40, 30]
unique = sorted(set(values))
print("\n10.", unique[-2])

# 11. Merge sorted arrays
a = [1, 3, 5]
b = [2, 4, 6]
i = j = 0
merged = []

while i < len(a) and j < len(b):
    if a[i] < b[j]:
        merged.append(a[i])
        i += 1
    else:
        merged.append(b[j])
        j += 1

merged.extend(a[i:])
merged.extend(b[j:])

print("\n11.", merged)

# 12. Find missing number
values = [1, 2, 4, 5]
n = 5
print("\n12.", n * (n + 1) // 2 - sum(values))

# 13. Find majority element
values = [2, 2, 1, 2, 2]
counts = {}

for value in values:
    counts[value] = counts.get(value, 0) + 1

majority = next(
    (value for value, count in counts.items() if count > len(values) // 2),
    None
)

print("\n13.", majority)

# 14. Find longest consecutive sequence
values = [100, 4, 200, 1, 3, 2]
numbers = set(values)
longest = 0

for value in numbers:
    if value - 1 not in numbers:
        current = value
        length = 1

        while current + 1 in numbers:
            current += 1
            length += 1

        longest = max(longest, length)

print("\n14.", longest)

# 15. Maximum subarray sum (Kadane's algorithm)
values = [-2, 1, -3, 4, -1, 2, 1, -5, 4]
current = maximum = values[0]

for value in values[1:]:
    current = max(value, current + value)
    maximum = max(maximum, current)

print("\n15.", maximum)
