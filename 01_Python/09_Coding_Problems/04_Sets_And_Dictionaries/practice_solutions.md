# Sets and Dictionaries – Practice Solutions

## Q1. Remove duplicates from a list.

```python
print(sorted(set([1, 2, 2, 3, 3])))
```
Output: `[1, 2, 3]`

## Q2. Find common elements between two lists.

```python
a = [1, 2, 3]
b = [2, 3, 4]
print(sorted(set(a) & set(b)))
```
Output: `[2, 3]`

## Q3. Count frequency of values.

```python
values = ["A", "B", "A"]
counts = {}

for value in values:
    counts[value] = counts.get(value, 0) + 1

print(counts)
```
Output: `{'A': 2, 'B': 1}`

## Q4. Find the first repeated element.

```python
values = [1, 2, 3, 2, 4]
seen = set()

for value in values:
    if value in seen:
        print(value)
        break
    seen.add(value)
```
Output: `2`

## Q5. Find the first non-repeating element.

```python
values = [4, 5, 4, 6, 5]
counts = {}

for value in values:
    counts[value] = counts.get(value, 0) + 1

print(next(x for x in values if counts[x] == 1))
```
Output: `6`

## Q6. Solve two-sum.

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
Output: `0 1`

## Q7. Group words by first character.

```python
words = ["apple", "ant", "ball"]
result = {}

for word in words:
    result.setdefault(word[0], []).append(word)

print(result)
```
Output: `{'a': ['apple', 'ant'], 'b': ['ball']}`

## Q8. Find duplicate customer IDs.

```python
ids = [101, 102, 101, 103]
seen = set()
duplicates = set()

for value in ids:
    if value in seen:
        duplicates.add(value)
    seen.add(value)

print(sorted(duplicates))
```
Output: `[101]`

## Q9. Find values only in the first dataset.

```python
a = {1, 2, 3}
b = {2, 3, 4}
print(sorted(a - b))
```
Output: `[1]`

## Q10. Invert a dictionary.

```python
data = {"A": 1, "B": 2}
print({v: k for k, v in data.items()})
```
Output: `{1: 'A', 2: 'B'}`

## Q11. Find the most frequent word.

```python
words = ["data", "python", "data", "sql"]
counts = {}

for word in words:
    counts[word] = counts.get(word, 0) + 1

print(max(counts, key=counts.get))
```
Output: `data`

## Q12. Merge two dictionaries.

```python
a = {"id": 101}
b = {"name": "Ravi"}

print({**a, **b})
```
Output: `{'id': 101, 'name': 'Ravi'}`

## Q13. Count successful and failed records.

```python
statuses = ["SUCCESS", "FAILED", "SUCCESS"]
from collections import Counter

print(dict(Counter(statuses)))
```
Output: `{'SUCCESS': 2, 'FAILED': 1}`

## Q14. Create a dictionary from two lists.

```python
keys = ["id", "name"]
values = [101, "Ravi"]

print(dict(zip(keys, values)))
```
Output: `{'id': 101, 'name': 'Ravi'}`

## Q15. Explain why dictionaries are useful in coding problems.

**Answer:** Dictionaries provide key-value lookup and are useful for counting, grouping, mapping, and tracking previously seen values.
