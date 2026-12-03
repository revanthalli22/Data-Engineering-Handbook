# Python Problem-Solving Techniques

## 1. How to approach coding interviews

Use this repeatable process:

1. Understand the requirement.
2. Clarify input and output.
3. Identify edge cases.
4. Select suitable data structures.
5. Write a simple solution first.
6. Improve time and space complexity.
7. Test the solution.

## 2. Brute force

Brute force means trying a straightforward solution before optimizing it.

Example: Find two values whose sum equals a target.

A nested loop checks every possible pair. This is simple but takes O(n²) time.

## 3. Hashing

Hashing uses sets or dictionaries for efficient lookups.

Example: Two Sum.

Instead of comparing every pair, store values already seen in a dictionary.

Average time complexity: O(n).

## 4. Two pointers

Two indexes move through a sequence.

Useful for:
- Palindrome checking.
- Reversing arrays.
- Pair sums in sorted arrays.
- Removing duplicates.

## 5. Sliding window

A sliding window processes a continuous portion of a sequence.

Useful for:
- Maximum sum of a fixed-size subarray.
- Moving averages.
- Longest substring problems.
- Rolling calculations.

## 6. Prefix sum

A prefix sum stores cumulative totals.

Example:

```python
values = [2, 4, 6]
prefix = [2, 6, 12]
```

It allows efficient range-sum calculations after preprocessing.

## 7. Sorting

Sorting can simplify problems involving:
- Ranking.
- Duplicates.
- Pair comparisons.
- Top and bottom values.

## 8. Binary search

Binary search repeatedly halves the search space in a sorted sequence.

Time complexity: O(log n).

## 9. Complexity analysis

| Pattern | Typical time complexity |
|---|---|
| Single traversal | O(n) |
| Nested traversal | O(n²) |
| Sorting | O(n log n) |
| Dictionary lookup | O(1) average |
| Binary search | O(log n) |

## 10. Edge cases

Always consider:
- Empty input.
- One element.
- Duplicate values.
- Negative numbers.
- Zero.
- Missing values.
- Unexpected data types.
- Very large input.

## 11. Interview questions

1. What is brute force? A straightforward exhaustive solution.
2. What is hashing? Using hash-based structures for efficient lookup.
3. What is two-pointer technique? Processing a sequence with two indexes.
4. What is sliding window? Maintaining a moving contiguous section of data.
5. What is prefix sum? Cumulative sums used for efficient range calculations.
6. What is binary search? Searching a sorted sequence by repeatedly halving the range.
7. What is time complexity? How runtime grows with input size.
8. What is space complexity? How additional memory usage grows with input size.
9. What is an edge case? An input condition that tests a boundary or unusual situation.
10. Why optimize code? To improve runtime, memory use, and scalability.
