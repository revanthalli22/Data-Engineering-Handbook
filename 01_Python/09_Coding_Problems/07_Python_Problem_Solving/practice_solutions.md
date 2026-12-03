# Python Problem-Solving – Practice Solutions

## Q1. Solve Two Sum using a dictionary.

```python
values = [2, 7, 11, 15]
target = 9
seen = {}

for i, value in enumerate(values):
    complement = target - value

    if complement in seen:
        print(seen[complement], i)
        break

    seen[value] = i
```
Output:
```text
0 1
```

## Q2. Reverse a list using two pointers.

```python
values = [1, 2, 3, 4]
left, right = 0, len(values) - 1

while left < right:
    values[left], values[right] = values[right], values[left]
    left += 1
    right -= 1

print(values)
```
Output: `[4, 3, 2, 1]`

## Q3. Find the maximum sum of three consecutive elements.

```python
values = [2, 1, 5, 1, 3, 2]
k = 3

window = sum(values[:k])
maximum = window

for i in range(k, len(values)):
    window += values[i] - values[i - k]
    maximum = max(maximum, window)

print(maximum)
```
Output: `9`

## Q4. Build prefix sums.

```python
values = [2, 4, 6, 8]
prefix = []

total = 0
for value in values:
    total += value
    prefix.append(total)

print(prefix)
```
Output: `[2, 6, 12, 20]`

## Q5. Find the sum between indexes 1 and 3 using prefix sums.

```python
values = [2, 4, 6, 8]
prefix = [2, 6, 12, 20]

left, right = 1, 3
result = prefix[right] - prefix[left - 1]

print(result)
```
Output: `18`

## Q6. Binary search for 30.

```python
values = [10, 20, 30, 40, 50]
target = 30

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

print(result)
```
Output: `2`

## Q7. Find the second largest distinct value.

```python
values = [10, 40, 20, 40, 30]
print(sorted(set(values))[-2])
```
Output: `30`

## Q8. Merge two sorted lists.

```python
a = [1, 3, 5]
b = [2, 4, 6]

result = sorted(a + b)
print(result)
```
Output: `[1, 2, 3, 4, 5, 6]`

## Q9. Find the missing number from 1 to 5.

```python
values = [1, 2, 4, 5]
n = 5

print(n * (n + 1) // 2 - sum(values))
```
Output: `3`

## Q10. Find the maximum subarray sum.

```python
values = [-2, 1, -3, 4, -1, 2, 1, -5, 4]

current = maximum = values[0]

for value in values[1:]:
    current = max(value, current + value)
    maximum = max(maximum, current)

print(maximum)
```
Output: `6`

## Q11. Find the longest consecutive sequence length.

```python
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

print(longest)
```
Output: `4`

## Q12. Explain brute force versus optimized solution.

**Answer:** Brute force tries a straightforward approach, often checking many combinations. An optimized solution uses a better algorithm or data structure to reduce time or memory requirements.

## Q13. What is the two-pointer technique?

**Answer:** It uses two indexes that move through a sequence to solve problems such as pair sums, reversing, and palindrome checking.

## Q14. What is sliding window?

**Answer:** It maintains a contiguous section of an array or string and updates that section as it moves, avoiding repeated calculations.

## Q15. What is binary search complexity?

**Answer:** O(log n) time on sorted data.

## Q16. What is the difference between time and space complexity?

**Answer:** Time complexity describes how runtime grows. Space complexity describes how memory usage grows.

## Q17. What is Kadane's algorithm?

**Answer:** An algorithm that finds the maximum sum of a contiguous subarray in O(n) time.

## Q18. Why use a set in the longest consecutive sequence problem?

**Answer:** It provides average O(1) membership checks, avoiding repeated linear searches.

## Q19. Why test empty lists?

**Answer:** Empty inputs expose boundary-condition errors such as accessing `values[0]` or dividing by zero.

## Q20. What is the difference between sorting and binary search?

**Answer:** Sorting orders data, typically in O(n log n). Binary search locates a target in sorted data in O(log n).
