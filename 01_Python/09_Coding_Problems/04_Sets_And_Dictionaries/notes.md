# Set and Dictionary Coding Problems

## 1. Sets

A set stores unique elements.

```python
values = {1, 2, 3}
```

Common operations:
- Union: `a | b`
- Intersection: `a & b`
- Difference: `a - b`
- Symmetric difference: `a ^ b`

Sets are useful for membership checks and duplicate detection.

## 2. Dictionaries

A dictionary stores key-value pairs.

```python
customer = {
    "id": 101,
    "name": "Ravi"
}
```

Common operations:
- Read: `customer["name"]`
- Safe read: `customer.get("city")`
- Add/update: `customer["city"] = "Chennai"`
- Remove: `pop()`
- Iterate: `items()`

## 3. Frequency counting

```python
values = ["A", "B", "A"]
counts = {}

for value in values:
    counts[value] = counts.get(value, 0) + 1

print(counts)
```

Output: `{'A': 2, 'B': 1}`

## 4. Two-sum using a dictionary

A dictionary can store previously seen values and their indexes.

This reduces a typical pair-search problem from O(n²) to O(n) average time.

## 5. Common interview patterns

- Remove duplicates.
- Find common elements.
- Find missing values.
- Count word frequencies.
- Find first repeated item.
- Find first non-repeated item.
- Group values by category.
- Invert a dictionary.
- Find two numbers with a target sum.
- Compare two datasets using sets.

## 6. Interview questions

1. Do sets allow duplicates? No.
2. Are sets ordered? They are not an index-based sequence; do not rely on iteration order.
3. Are dictionary keys unique? Yes.
4. What does `get()` do? Safely retrieves a value with an optional default.
5. What is `setdefault()`? Returns an existing value or inserts a default.
6. What is dictionary frequency counting? Maintaining a count per key.
7. Why use sets for membership? Average membership lookup is O(1).
8. What is a hashable value? A value with a stable hash that can be used as a set element or dictionary key.
