# List and Tuple Coding Problems

## 1. Lists

A list is an ordered, mutable collection.

```python
numbers = [10, 20, 30]
```

Common operations:
- Indexing and slicing.
- Adding with `append()` and `extend()`.
- Removing with `remove()`, `pop()`, and `del`.
- Sorting with `sort()`.
- Reversing with `reverse()`.

## 2. Tuples

A tuple is an ordered, immutable collection.

```python
coordinates = (10, 20)
```

Tuples are useful for fixed collections and unpacking multiple returned values.

## 3. Important coding patterns

### Find the maximum without max()

```python
numbers = [10, 40, 20]

largest = numbers[0]

for number in numbers:
    if number > largest:
        largest = number

print(largest)
```

Output: `40`

### Find the second largest distinct number

```python
numbers = [10, 40, 20, 40, 30]

unique = sorted(set(numbers))
print(unique[-2])
```

Output: `30`

### Remove duplicates while preserving order

```python
numbers = [1, 2, 1, 3, 2]
result = list(dict.fromkeys(numbers))

print(result)
```

Output: `[1, 2, 3]`

### Find common elements

```python
a = [1, 2, 3]
b = [2, 3, 4]

print(list(set(a) & set(b)))
```

Output order is not guaranteed.

## 4. Two-pointer technique

Two pointers are positions used to process a sequence efficiently.

Common applications:
- Reverse a list in place.
- Check a palindrome.
- Find pairs in sorted arrays.
- Remove duplicates from sorted arrays.

## 5. Complexity

| Operation | Typical complexity |
|---|---|
| List index access | O(1) |
| List search | O(n) |
| Append | O(1) amortized |
| Insert at beginning | O(n) |
| Sorting | O(n log n) |
| Tuple index access | O(1) |

## 6. Interview questions

1. Are lists mutable? Yes.
2. Are tuples mutable? No.
3. What is slicing? Extracting a sequence portion.
4. What does `append()` do? Adds one item.
5. What does `extend()` do? Adds elements from an iterable.
6. What is a two-pointer technique? Uses two indexes to process data.
7. How do you remove duplicates preserving order? Use a set for tracking or `dict.fromkeys()`.
8. What is the second largest distinct value? The second highest unique value.
