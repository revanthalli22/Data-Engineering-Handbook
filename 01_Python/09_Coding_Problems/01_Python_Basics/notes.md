# Python Basics – Coding Problems

## 1. Problem-solving approach

Before writing code:

1. Understand the problem.
2. Identify the input.
3. Identify the expected output.
4. Break the logic into small steps.
5. Write Python code.
6. Test with normal, boundary, and invalid inputs.

## 2. Variables and calculations

A variable stores a value.

```python
a = 10
b = 20
total = a + b
print(total)
```

Output: `30`

## 3. Conditional statements

Use `if`, `elif`, and `else` to make decisions.

```python
amount = 1500

if amount >= 1000:
    print("High")
else:
    print("Low")
```

Output: `High`

## 4. Loops

A `for` loop iterates over a sequence. A `while` loop repeats while a condition is true.

```python
for number in range(1, 4):
    print(number)
```

Output:
```text
1
2
3
```

## 5. Common beginner problem patterns

- Even or odd.
- Positive, negative, or zero.
- Largest of two or three numbers.
- Sum of first N numbers.
- Multiplication table.
- Factorial.
- Prime number.
- Fibonacci sequence.
- Reverse a number.
- Sum of digits.

## 6. Important concepts

### Modulo operator

`%` returns the remainder.

```python
print(10 % 3)
```

Output: `1`

Used for even/odd checks:

```python
number % 2 == 0
```

### Integer division

`//` returns the floor of a division.

```python
print(17 // 5)
```

Output: `3`

Useful for extracting digits from an integer.

### Accumulator

An accumulator stores a running result.

```python
total = 0

for number in [10, 20, 30]:
    total += number

print(total)
```

Output: `60`

### Counter

A counter tracks how many times something happens.

```python
count = 0

for number in [10, 20, 30]:
    count += 1

print(count)
```

Output: `3`

## 7. Time complexity introduction

Time complexity describes how an algorithm's work grows as input size increases.

| Complexity | Meaning | Example |
|---|---|---|
| O(1) | Constant | Access an array element by index |
| O(n) | Linear | Scan all elements |
| O(n²) | Quadratic | Compare every pair using nested loops |
| O(log n) | Logarithmic | Binary search on sorted data |

## 8. Interview questions

1. What is the difference between `=` and `==`? Assignment versus comparison.
2. What does `%` do? Returns the remainder.
3. What is `//`? Floor division.
4. What does `range(1, 5)` produce? 1, 2, 3, 4.
5. What is an accumulator? A variable used to maintain a running result.
6. What is a counter? A variable used to track occurrences.
7. What is a boundary condition? An edge case such as an empty input or zero.
8. What is time complexity? A description of how algorithmic work grows with input size.
