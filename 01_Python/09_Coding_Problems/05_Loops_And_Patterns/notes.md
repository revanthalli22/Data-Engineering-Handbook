# Loops and Pattern Coding Problems

## 1. What are loops?

Loops execute a block of code repeatedly.

- `for`: iterates over a sequence or iterable.
- `while`: repeats while a condition is true.

## 2. Important loop functions

### range()

```python
for i in range(1, 5):
    print(i)
```

Output: 1, 2, 3, 4.

### enumerate()

Returns an index and value.

```python
for index, value in enumerate(["A", "B"]):
    print(index, value)
```

### zip()

Combines corresponding elements from iterables.

```python
for name, city in zip(["Ravi", "Priya"], ["Chennai", "Mumbai"]):
    print(name, city)
```

## 3. Loop control statements

| Statement | Purpose |
|---|---|
| `break` | Exits the loop |
| `continue` | Skips the current iteration |
| `pass` | Does nothing; placeholder statement |

## 4. Nested loops

A nested loop is a loop inside another loop.

```python
for i in range(1, 3):
    for j in range(1, 3):
        print(i, j)
```

## 5. Pattern printing

Patterns help build an understanding of nested loops.

Example:

```text
*
**
***
****
```

The outer loop controls rows. The inner operation controls the number of stars.

## 6. Common interview patterns

- Print number patterns.
- Print star patterns.
- Reverse a pattern.
- Find pairs using nested loops.
- Generate multiplication tables.
- Iterate over nested lists.
- Process multiple datasets.
- Use `enumerate()` and `zip()`.

## 7. Complexity

A single loop over n items is usually O(n). Two nested loops over n items are usually O(n²).

## 8. Interview questions

1. Difference between for and while? Iterable iteration versus condition-based repetition.
2. What does `break` do? Exits the nearest loop.
3. What does `continue` do? Skips the current iteration.
4. What does `pass` do? Acts as a placeholder.
5. What is a nested loop? A loop inside another loop.
6. What does `enumerate()` return? Index-value pairs.
7. What does `zip()` do? Iterates over corresponding values from multiple iterables.
8. What is an infinite loop? A loop whose stopping condition is never reached.
